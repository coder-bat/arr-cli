"""Tests for Radarr core modules."""
import pytest
from unittest.mock import Mock, patch
from cli_anything.radarr.core.client import RadarrAPIClient
from cli_anything.radarr.core.config import RadarrConfig


class TestRadarrAPIClient:
    """Test Radarr API client."""

    def test_client_initialization(self):
        """Test client initialization."""
        client = RadarrAPIClient(host="localhost", port=7878, api_key="test_key")
        assert client.host == "localhost"
        assert client.port == 7878
        assert client.api_key == "test_key"
        assert client.base_url == "http://localhost:7878/api/v3"

    def test_client_initialization_with_ssl(self):
        """Test client initialization with SSL."""
        client = RadarrAPIClient(host="localhost", port=7878, api_key="test_key", use_ssl=True)
        assert client.base_url == "https://localhost:7878/api/v3"

    @patch("requests.Session.request")
    def test_test_connection_success(self, mock_request):
        """Test successful connection."""
        mock_response = Mock()
        mock_response.json.return_value = {"version": "5.0.0"}
        mock_response.raise_for_status.return_value = None
        mock_request.return_value = mock_response

        client = RadarrAPIClient(host="localhost", port=7878, api_key="test_key")
        assert client.test_connection() is True

    @patch("requests.Session.request")
    def test_test_connection_failure(self, mock_request):
        """Test connection failure."""
        mock_request.side_effect = Exception("Connection failed")

        client = RadarrAPIClient(host="localhost", port=7878, api_key="test_key")
        assert client.test_connection() is False


class TestRadarrConfig:
    """Test Radarr configuration."""

    @patch("pathlib.Path.exists", return_value=False)
    @patch("pathlib.Path.mkdir")
    def test_config_dir_creation(self, mock_mkdir, mock_exists):
        """Test config directory creation."""
        RadarrConfig.ensure_config_dir()
        mock_mkdir.assert_called_once()

    @patch("builtins.open", create=True)
    @patch("pathlib.Path.exists", return_value=False)
    @patch("pathlib.Path.mkdir")
    def test_save_config(self, mock_mkdir, mock_exists, mock_open):
        """Test saving configuration."""
        config = {"host": "localhost", "port": "7878"}
        RadarrConfig.save_config(config)
        mock_mkdir.assert_called()


if __name__ == "__main__":
    pytest.main([__file__])
