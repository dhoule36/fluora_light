import aiohttp
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

class FluoraAPI:
    """Handle API communication with Fluora."""

    def __init__(self, hass: HomeAssistant, hostname: str, port: int):
        self._hass = hass
        self._hostname = hostname
        self._port = port
        self._base_url = f"http://{hostname}:{port}"
        # This uses the official HA way to get a network session
        self._session = async_get_clientsession(hass)

    async def get_value(self, route):
        """Get data from the plant."""
        try:
            async with self._session.get(f"{self._base_url}{route}", timeout=5) as response:
                if response.status == 200:
                    return await response.json()
        except Exception:
            return None

    async def set_value(self, route, data):
        """Send data to the plant."""
        try:
            # We use a POST request to update settings/state
            await self._session.post(f"{self._base_url}{route}", json=data, timeout=5)
        except Exception:
            pass
