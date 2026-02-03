from datetime import timedelta
import logging
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from .const import DOMAIN, LOGGER, ROUTE_STATE, LightState, EFFECT_AUTO

_LOGGER = logging.getLogger(__name__)

class LightCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, api):
        super().__init__(
            hass, 
            _LOGGER, 
            name=DOMAIN, 
            update_interval=timedelta(seconds=10)
        )
        self.api = api
        self.state = {
            LightState.POWER: False,
            LightState.BRIGHTNESS: 128,
            LightState.EFFECT: EFFECT_AUTO,
        }

    async def _async_update_data(self):
        # Fetch status from plant
        data = await self.api.get_value(ROUTE_STATE)
        if data:
            self.state.update(data)
        return data

    async def async_update_state(self, key, value):
        # Update local state immediately for speed
        self.state[key] = value
        self.async_set_updated_data(self.state)
        # Send to device
        await self.api.set_value(ROUTE_STATE, {key: value})
