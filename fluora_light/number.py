"""Number platform for Fluora Light."""
from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DOMAIN,
    ROUTE_ANIMATION_COLOR,
    ROUTE_ANIMATION_SPEED,
    ROUTE_ANIMATION_SIZE,
    ROUTE_AUDIO_GAIN,
    ROUTE_AUDIO_ATTACK,
    ROUTE_AUDIO_RELEASE,
    ROUTE_PALETTE_HUE,
    ROUTE_PALETTE_SATURATION,
)

# Optional: Map names to icons for a better UI
ICONS = {
    "Color": "mdi:palette",
    "Speed": "mdi:speedometer",
    "Size": "mdi:resize",
    "Audio Gain": "mdi:volume-high",
    "Audio Attack": "mdi:waveform",
    "Audio Release": "mdi:waveform",
    "Hue": "mdi:color-helper",
    "Saturation": "mdi:water-percent",
}

async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora number entities."""
    api = hass.data[DOMAIN][entry.entry_id]["api"]
    
    entities = [
        FluoraNumber(api, entry, "Color", ROUTE_ANIMATION_COLOR, 0, 1, 0.01),
        FluoraNumber(api, entry, "Speed", ROUTE_ANIMATION_SPEED, 0, 1, 0.01),
        FluoraNumber(api, entry, "Size", ROUTE_ANIMATION_SIZE, 0, 1, 0.01),
        FluoraNumber(api, entry, "Audio Gain", ROUTE_AUDIO_GAIN, 0, 1, 0.01),
        FluoraNumber(api, entry, "Audio Attack", ROUTE_AUDIO_ATTACK, 0, 1, 0.01),
        FluoraNumber(api, entry, "Audio Release", ROUTE_AUDIO_RELEASE, 0, 1, 0.01),
        FluoraNumber(api, entry, "Hue", ROUTE_PALETTE_HUE, 0, 1, 0.01),
        FluoraNumber(api, entry, "Saturation", ROUTE_PALETTE_SATURATION, 0, 1, 0.01),
    ]
    
    async_add_entities(entities)

class FluoraNumber(NumberEntity):
    """Number entity for Fluora parameters."""
    
    def __init__(self, api, entry: ConfigEntry, name: str, route: str, min_val: float, max_val: float, step: float):
        """Initialize the number entity."""
        self._api = api
        self._route = route
        self._attr_name = name
        self._attr_unique_id = f"{entry.entry_id}_{name.lower().replace(' ', '_')}"
        self._attr_native_min_value = min_val
        self._attr_native_max_value = max_val
        self._attr_native_step = step
        self._attr_mode = NumberMode.SLIDER
        self._attr_native_value = None
        self._attr_icon = ICONS.get(name, "mdi:tune")
        
        # Link to the main Fluora device
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
        }
        
    async def async_update(self):
        """Update the current value."""
        self._attr_native_value = await self._api.get_value(self._route)
    
    async def async_set_native_value(self, value: float) -> None:
        """Set new value."""
        await self._api.set_value(self._route, value)
        self.async_write_ha_state() # Update UI immediately
        self._attr_native_value = value
        
