"""API Helper for Fluora Light."""
import asyncio
import async_timeout
from homeassistant.helpers.aiohttp_client import async_get_clientsession

class FluoraAPI:
    """Handle HTTP communication with Fluora."""

    def __init__(self, hass, hostname):
        """Initialize the API."""
        self._hass = hass
        self._hostname = hostname
        # Use the built-in HA session to keep the 'pipe' open and fast
        self._session = async_get_clientsession(hass)
        self._base_url = f"http://{hostname}"

    async def get_value(self, route):
        """Get a value from the device."""
        url = f"{self._base_url}{route}"
        try:
            async with async_timeout.timeout(5):
                async with self._session.get(url) as response:
                    if response.status == 200:
                        return await response.json()
        except Exception:
            return None

    async def set_value(self, route, value):
        """Set a value on the device."""
        url = f"{self._base_url}{route}"
        # We use a shorter timeout for setting values to keep the UI snappy
        try:
            async with async_timeout.timeout(3):
                async with self._session.post(url, json=value) as response:
                    return response.status == 200
        except Exception:
            return False

    async def trigger(self, route):
        """Trigger an action (no payload)."""
        url = f"{self._base_url}{route}"
        try:
            async with self._session.post(url) as response:
                return response.status == 200
        except Exception:
            return False
