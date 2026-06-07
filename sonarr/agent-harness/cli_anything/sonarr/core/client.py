"""Sonarr API client for interacting with Sonarr server."""
import requests
from typing import Any, Dict, Optional, List
import json


class SonarrAPIClient:
    """Client for Sonarr REST API."""

    def __init__(self, host: str = "localhost", port: int = 8989, api_key: str = "", use_ssl: bool = False):
        """Initialize Sonarr API client.
        
        Args:
            host: Sonarr server hostname
            port: Sonarr server port
            api_key: API key for authentication
            use_ssl: Use HTTPS instead of HTTP
        """
        self.host = host
        self.port = port
        self.api_key = api_key
        self.use_ssl = use_ssl
        self.base_url = f"{'https' if use_ssl else 'http'}://{host}:{port}/api/v3"
        self.session = requests.Session()
        if api_key:
            self.session.headers.update({"X-Api-Key": api_key})

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make API request to Sonarr.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (without base URL)
            **kwargs: Additional arguments to pass to requests

        Returns:
            Response JSON as dictionary

        Raises:
            requests.exceptions.HTTPError: On non-2xx response (with body in args[0])
        """
        url = f"{self.base_url}/{endpoint}"
        response = self.session.request(method, url, **kwargs)
        if not response.ok:
            # Surface the actual error body — Sonarr v4 returns useful JSON
            # like [{"errorMessage":"...","propertyName":"..."}] on 400s.
            try:
                detail = response.json()
            except Exception:
                detail = response.text
            raise requests.exceptions.HTTPError(
                f"{response.status_code} {response.reason} for {method} {url}: {detail}",
                response=response,
            )
        if response.text:
            return response.json()
        return {}

    def get_series(self) -> List[Dict[str, Any]]:
        """Get list of all series."""
        return self._request("GET", "series")

    def get_series_by_id(self, series_id: int) -> Dict[str, Any]:
        """Get series by ID."""
        return self._request("GET", f"series/{series_id}")

    def search_series(self, term: str) -> List[Dict[str, Any]]:
        """Search for series by term."""
        return self._request("GET", "series/lookup", params={"term": term})

    def add_series(
        self,
        tvdb_id: int,
        quality_profile_id: int = 1,
        root_folder_path: str = "/tv",
        monitor: str = "all",
        search_for_missing: bool = True,
    ) -> Dict[str, Any]:
        """Add series to Sonarr.

        Sonarr v4's POST /series endpoint rejects bare {tvdbId, ...} payloads
        with 400 — it expects the full lookup object (title, seasons, etc.)
        plus an addOptions block. We do a term-less lookup keyed on tvdbId
        and merge the user's choices in.

        Args:
            tvdb_id: TVDB id of the series to add.
            quality_profile_id: Sonarr qualityProfileId (default 1).
            root_folder_path: Sonarr rootFolderPath (default /tv).
            monitor: 'all' | 'future' | 'missing' | 'existing' | 'none' (passed to addOptions).
            search_for_missing: If True, kick off a search for missing episodes after add.
        """
        # Lookup the full series object the way the web UI would
        lookup_hits = self._request(
            "GET", "series/lookup", params={"term": f"tvdb:{tvdb_id}"}
        )
        # Fallback: scan a broader term search if the tvdb: shortcut isn't recognized
        if not lookup_hits:
            lookup_hits = self._request(
                "GET", "series/lookup", params={"term": str(tvdb_id)}
            )
        # Coerce to list of dicts in case the endpoint returned something else
        candidates: List[Dict[str, Any]] = [
            h for h in (lookup_hits or []) if isinstance(h, dict)
        ]
        match: Optional[Dict[str, Any]] = next(
            (h for h in candidates if h.get("tvdbId") == tvdb_id), None
        )
        if match is None and candidates:
            match = candidates[0]
        if match is None:
            raise ValueError(
                f"No series found for TVDB id {tvdb_id} via /series/lookup"
            )

        # Inject the user's choices and required add fields
        match["qualityProfileId"] = quality_profile_id
        match["rootFolderPath"] = root_folder_path
        match["monitored"] = True
        match["seasonFolder"] = match.get("seasonFolder", True)
        match["addOptions"] = {
            "monitor": monitor,
            "searchForMissingEpisodes": search_for_missing,
            "searchForCutoffUnmetEpisodes": False,
        }
        # Strip server-assigned / lookup-only fields
        for k in ("id", "statistics", "remotePoster", "remoteFanart"):
            match.pop(k, None)

        return self._request("POST", "series", json=match)

    def delete_series(self, series_id: int, delete_files: bool = False) -> None:
        """Delete series from Sonarr."""
        params = {"deleteFiles": delete_files}
        self._request("DELETE", f"series/{series_id}", params=params)

    def get_episodes(self, series_id: int) -> List[Dict[str, Any]]:
        """Get episodes for a series."""
        return self._request("GET", "episode", params={"seriesId": series_id})

    def get_episode_by_id(self, episode_id: int) -> Dict[str, Any]:
        """Get episode by ID."""
        return self._request("GET", f"episode/{episode_id}")

    def search_episode(self, episode_id: int) -> Dict[str, Any]:
        """Trigger manual search for episode."""
        return self._request("POST", f"command", json={
            "name": "EpisodeSearch",
            "episodeIds": [episode_id]
        })

    def get_queue(self) -> List[Dict[str, Any]]:
        """Get download queue.

        Sonarr v3's /queue endpoint returns a paginated envelope of the form
        {page, pageSize, sortKey, sortDirection, totalRecords, records: [...]}.
        The CLI consumers expect a flat list, so we unwrap ``records`` here.
        Older / newer Sonarr variants that return a bare list pass through
        unchanged.
        """
        response = self._request("GET", "queue")
        if isinstance(response, dict) and "records" in response:
            records = response["records"]
            return records if isinstance(records, list) else []
        if isinstance(response, list):
            return response
        return []

    def get_quality_profiles(self) -> List[Dict[str, Any]]:
        """Get quality profiles."""
        return self._request("GET", "qualityprofile")

    def get_quality_profile_by_id(self, profile_id: int) -> Dict[str, Any]:
        """Get quality profile by ID."""
        return self._request("GET", f"qualityprofile/{profile_id}")

    def get_history(self, page: int = 1, page_size: int = 10) -> Dict[str, Any]:
        """Get download history."""
        return self._request("GET", "history", params={
            "page": page,
            "pageSize": page_size,
            "sortKey": "date",
            "sortDirection": "descending"
        })

    def get_calendar(self, start: Optional[str] = None, end: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get calendar of episodes."""
        params = {}
        if start:
            params["start"] = start
        if end:
            params["end"] = end
        return self._request("GET", "calendar", params=params)

    def get_system_status(self) -> Dict[str, Any]:
        """Get system status."""
        return self._request("GET", "system/status")

    def test_connection(self) -> bool:
        """Test connection to Sonarr server."""
        try:
            self.get_system_status()
            return True
        except Exception:
            return False
