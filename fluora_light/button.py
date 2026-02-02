"""Button platform for Fluora Light."""
from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DOMAIN,
    ROUTE_REBOOT,
    ROUTE_CHECK_UPDATE,
    ROUTE_EXECUTE_UPDATE,
    ROUTE_NOTIFY_SUCCESS,
)

async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora button entities."""
    api = hass.data[DOMAIN][entry.entry_id]["api"]
    
    entities = [
        FluoraButton(api, entry, "Reboot", ROUTE_REBOOT, "mdi:restart"),
        FluoraButton(api, entry, "Check Update", ROUTE_CHECK_UPDATE, "mdi:update"),
        FluoraButton(api, entry, "Update Firmware", ROUTE_EXECUTE_UPDATE, "mdi:download"),
        FluoraButton(api, entry, "Test Notification", ROUTE_NOTIFY_SUCCESS, "mdi:bell-ring"),
    ]
    
    async_add_entities(entities)

class FluoraButton(ButtonEntity):
    """Button entity for Fluora actions."""
    
    def __init__(self, api, entry: ConfigEntry, name: str, route: str, icon: str):
        """Initialize the button entity."""
        self._api = api
        self._route = route
        self._attr_name = name
        self._attr_icon = icon
        self._attr_unique_id = f"{entry.entry_id}_{name.lower().replace(' ', '_')}"
        
        # Link to the main Fluora device
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
        }
        
    async def async_press(self) -> None:
        """Handle the button press."""
        await self._api.trigger(self._route)
