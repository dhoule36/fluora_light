"""Switch platform for Fluora Light."""
from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DOMAIN,
    ROUTE_LIGHT_SENSOR,
    ROUTE_ON_EVENT_ENABLED,
    ROUTE_OFF_EVENT_ENABLED,
    ROUTE_HIGHLIGHT,
)

async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora switch entities."""
    api = hass.data[DOMAIN][entry.entry_id]["api"]
    
    entities = [
        FluoraSwitch(api, entry, "Light Sensor", ROUTE_LIGHT_SENSOR, "mdi:brightness-auto"),
        FluoraSwitch(api, entry, "Schedule On", ROUTE_ON_EVENT_ENABLED, "mdi:clock-start"),
        FluoraSwitch(api, entry, "Schedule Off", ROUTE_OFF_EVENT_ENABLED, "mdi:clock-end"),
        FluoraSwitch(api, entry, "Notifications", ROUTE_HIGHLIGHT, "mdi:bell"),
    ]
    
    async_add_entities(entities)

class FluoraSwitch(SwitchEntity):
    """Switch entity for Fluora features."""
    
    def __init__(self, api, entry: ConfigEntry, name: str, route: str, icon: str):
        """Initialize the switch entity."""
        self._api = api
        self._route = route
        self._attr_name = name
        self._attr_icon = icon
        self._attr_unique_id = f"{entry.entry_id}_{name.lower().replace(' ', '_')}"
        self._attr_is_on = None
        
        # Aligns these switches with the main device
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
        }
        
    async def async_update(self):
        """Update the current state."""
        self._attr_is_on = await self._api.get_value(self._route)
    
    async def async_turn_on(self, **kwargs) -> None:
        """Turn on the switch."""
        if await self._api.set_value(self._route, True):
            self.async_write_ha_state()
            self._attr_is_on = True
    
    async def async_turn_off(self, **kwargs) -> None:
        """Turn off the switch."""
        if await self._api.set_value(self._route, False):
            self.async_write_ha_state()
            self._attr_is_on = False
            
