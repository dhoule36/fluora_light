"""Fluora API helper."""
import aiohttp
import logging
import async_timeout
from homeassistant.helpers.aiohttp_client import async_get_clientsession

_LOGGER = logging.getLogger(__name__)

class FluoraAPI:
    """API wrapper for Fluora device."""
    
    def __init__(self, hass, ip_address: str):
        """Initialize the API."""
        self.hass = hass
        self.ip = ip_address
        self.base_url = f"http://{ip_address}"
        # Use the shared Home Assistant session
        self.session = async_get_clientsession(hass)
        
    async def get_value(self, route: str):
        """Get a value from the device."""
        try:
            with async_timeout.timeout(5):
                async with self.session.get(f"{self.base_url}{route}") as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get("value")
        except Exception as e:
            _LOGGER.error(f"Error getting {route}: {e}")
            return None
    
    async def set_value(self, route: str, value):
        """Set a value on the device."""
        try:
            payload = {"value": value}
            with async_timeout.timeout(5):
                async with self.session.post(
                    f"{self.base_url}{route}",
                    json=payload
                ) as response:
                    return response.status == 200
        except Exception as e:
            _LOGGER.error(f"Error setting {route}: {e}")
            return False
    
    async def trigger(self, route: str):
        """Trigger an action."""
        try:
            with async_timeout.timeout(5):
                async with self.session.post(f"{self.base_url}{route}") as response:
                    return response.status == 200
        except Exception as e:
            _LOGGER.error(f"Error triggering {route}: {e}")
            return False
