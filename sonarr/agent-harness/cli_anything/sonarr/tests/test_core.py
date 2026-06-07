"""Tests for Sonarr core modules."""
import pytest
from unittest.mock import Mock, patch
from cli_anything.sonarr.core.client import SonarrAPIClient
from cli_anything.sonarr.core.config import SonarrConfig


class TestSonarrAPIClient:
    """Test Sonarr API client."""

    def test_client_initialization(self):
        """Test client initialization."""
        client = SonarrAPIClient(host="localhost", port=8989, api_key="test_key")
        assert client.host == "localhost"
        assert client.port == 8989
        assert client.api_key == "test_key"
        assert client.base_url == "http://localhost:8989/api/v3"

    def test_client_initialization_with_ssl(self):
        """Test client initialization with SSL."""
        client = SonarrAPIClient(host="localhost", port=8989, api_key="test_key", use_ssl=True)
        assert client.base_url == "https://localhost:8989/api/v3"

    @patch("requests.Session.request")
    def test_test_connection_success(self, mock_request):
        """Test successful connection."""
        mock_response = Mock()
        mock_response.json.return_value = {"version": "4.0.0"}
        mock_response.raise_for_status.return_value = None
        mock_request.return_value = mock_response

        client = SonarrAPIClient(host="localhost", port=8989, api_key="test_key")
        assert client.test_connection() is True

    @patch("requests.Session.request")
    def test_test_connection_failure(self, mock_request):
        """Test connection failure."""
        mock_request.side_effect = Exception("Connection failed")

        client = SonarrAPIClient(host="localhost", port=8989, api_key="test_key")
        assert client.test_connection() is False


class TestSonarrConfig:
    """Test Sonarr configuration."""

    @patch("pathlib.Path.exists", return_value=False)
    @patch("pathlib.Path.mkdir")
    def test_config_dir_creation(self, mock_mkdir, mock_exists):
        """Test config directory creation."""
        SonarrConfig.ensure_config_dir()
        mock_mkdir.assert_called_once()

    @patch("builtins.open", create=True)
    @patch("pathlib.Path.exists", return_value=False)
    @patch("pathlib.Path.mkdir")
    def test_save_config(self, mock_mkdir, mock_exists, mock_open):
        """Test saving configuration."""
        config = {"host": "localhost", "port": "8989"}
        SonarrConfig.save_config(config)
        mock_mkdir.assert_called()


if __name__ == "__main__":
    pytest.main([__file__])
