"""Fluora API helper."""
import aiohttp
import logging

_LOGGER = logging.getLogger(__name__)

class FluoraAPI:
    """API wrapper for Fluora device."""
    
    def __init__(self, ip_address: str):
        """Initialize the API."""
        self.ip = ip_address
        self.base_url = f"http://{ip_address}"
        
    async def get_value(self, route: str):
        """Get a value from the device."""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.base_url}{route}") as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get("value")
        except Exception as e:
            _LOGGER.error(f"Error getting {route}: {e}")
            return None
    
    async def set_value(self, route: str, value):
        """Set a value on the device."""
        try:
            async with aiohttp.ClientSession() as session:
                payload = {"value": value}
                async with session.post(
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
            async with aiohttp.ClientSession() as session:
                async with session.post(f"{self.base_url}{route}") as response:
                    return response.status == 200
        except Exception as e:
            _LOGGER.error(f"Error triggering {route}: {e}")
            return False
    
    async def get_config(self):
        """Get full device configuration."""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.base_url}/pixelair") as response:
                    if response.status == 200:
                        return await response.json()
        except Exception as e:
            _LOGGER.error(f"Error getting config: {e}")
            return None
