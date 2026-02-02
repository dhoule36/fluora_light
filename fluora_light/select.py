"""Select platform for Fluora Light."""
from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, ANIMATIONS, ROUTE_ACTIVE_ANIMATION

async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora select entities."""
    # This pulls from the dictionary we set up in __init__.py
    api = hass.data[DOMAIN][entry.entry_id]["api"]
    
    async_add_entities([
        FluoraAnimationSelect(api, entry),
    ])

class FluoraAnimationSelect(SelectEntity):
    """Select entity for Fluora animations."""
    
    def __init__(self, api, entry: ConfigEntry):
        """Initialize the select entity."""
        self._api = api
        self._attr_name = "Animation"
        self._attr_unique_id = f"{entry.entry_id}_animation"
        self._attr_options = ANIMATIONS
        self._attr_current_option = None
        
        # This keeps the select entity grouped with the Light in the UI
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
        }
        
    async def async_update(self):
        """Update the current animation."""
        index = await self._api.get_value(ROUTE_ACTIVE_ANIMATION)
        if index is not None and 0 <= index < len(ANIMATIONS):
            self._attr_current_option = ANIMATIONS[index]
    
    async def async_select_option(self, option: str) -> None:
        """Change the selected animation."""
        if option in ANIMATIONS:
            index = ANIMATIONS.index(option)
            # Sends the numerical index of the animation to the device
            await self._api.set_value(ROUTE_ACTIVE_ANIMATION, index)
            self._attr_current_option = option
            # Tell HA the state changed so the UI updates immediately
            self.async_write_ha_state()
