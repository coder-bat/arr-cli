"""Radarr API client for interacting with Radarr server."""
import requests
from typing import Any, Dict, Optional, List
import json


class RadarrAPIClient:
    """Client for Radarr REST API."""

    def __init__(self, host: str = "localhost", port: int = 7878, api_key: str = "", use_ssl: bool = False):
        """Initialize Radarr API client.
        
        Args:
            host: Radarr server hostname
            port: Radarr server port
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
        """Make API request to Radarr.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (without base URL)
            **kwargs: Additional arguments to pass to requests
            
        Returns:
            Response JSON as dictionary
            
        Raises:
            requests.exceptions.RequestException: On request failure
        """
        url = f"{self.base_url}/{endpoint}"
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        
        if response.text:
            return response.json()
        return {}

    def get_movies(self) -> List[Dict[str, Any]]:
        """Get list of all movies."""
        return self._request("GET", "movie")

    def get_movie_by_id(self, movie_id: int) -> Dict[str, Any]:
        """Get movie by ID."""
        return self._request("GET", f"movie/{movie_id}")

    def search_movie(self, term: str) -> List[Dict[str, Any]]:
        """Search for movie by term."""
        return self._request("GET", "movie/lookup", params={"term": term})

    def add_movie(self, tmdb_id: int, quality_profile_id: int = 1, root_folder_path: str = "/movies") -> Dict[str, Any]:
        """Add movie to Radarr."""
        data = {
            "tmdbId": tmdb_id,
            "qualityProfileId": quality_profile_id,
            "rootFolderPath": root_folder_path,
            "monitored": True,
        }
        return self._request("POST", "movie", json=data)

    def delete_movie(self, movie_id: int, delete_files: bool = False) -> None:
        """Delete movie from Radarr."""
        params = {"deleteFiles": delete_files}
        self._request("DELETE", f"movie/{movie_id}", params=params)

    def get_queue(self) -> List[Dict[str, Any]]:
        """Get download queue."""
        return self._request("GET", "queue")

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

    def search_movie_by_id(self, movie_id: int) -> Dict[str, Any]:
        """Trigger manual search for movie."""
        return self._request("POST", f"command", json={
            "name": "MoviesSearch",
            "movieIds": [movie_id]
        })

    def get_system_status(self) -> Dict[str, Any]:
        """Get system status."""
        return self._request("GET", "system/status")

    def test_connection(self) -> bool:
        """Test connection to Radarr server."""
        try:
            self.get_system_status()
            return True
        except Exception:
            return False
