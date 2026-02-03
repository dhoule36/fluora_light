"""Light platform for Fluora."""
from __future__ import annotations

from typing import Any
import logging

from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_EFFECT,
    ColorMode,
    LightEntity,
    LightEntityFeature,
    LightEntityDescription,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant import config_entries

from .coordinator import LightCoordinator, LightState
from .entity import FluoraLightBaseEntity
from .const import DOMAIN, EFFECT_LIST

_LOGGER = logging.getLogger(__name__)

# Setting name=None ensures it uses the Device Name for the power toggle
light_description = LightEntityDescription(
    key="light",
    name=None,
)

async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: config_entries.ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora Light entry."""
    data = hass.data[DOMAIN][config_entry.entry_id]
    coordinator = data["coordinator"]
    
    async_add_entities([FluoraLightEntity(coordinator, light_description)], True)


class FluoraLightEntity(FluoraLightBaseEntity, LightEntity):
    """Representation of a Fluora Light."""

    _attr_has_entity_name = True
    _attr_color_mode = ColorMode.BRIGHTNESS
    _attr_supported_color_modes = {ColorMode.BRIGHTNESS}
    _attr_supported_features = LightEntityFeature.EFFECT

    def __init__(self, coordinator: LightCoordinator, description: LightEntityDescription) -> None:
        """Initialize a FluoraLight."""
        super().__init__(coordinator, description)
        self.coordinator = coordinator
        self._attr_effect_list = EFFECT_LIST

    @property
    def brightness(self) -> int | None:
        """Return the brightness of this light between 0..255."""
        return self.coordinator.state.get(LightState.BRIGHTNESS)

    @property
    def effect(self) -> str | None:
        """Return the current effect."""
        return self.coordinator.state.get(LightState.EFFECT)

    @property
    def is_on(self) -> bool:
        """Return true if light is on."""
        return self.coordinator.state.get(LightState.POWER, False)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn on the light instantly (Optimistic)."""
        # 1. Update internal state and UI instantly
        self.coordinator.state[LightState.POWER] = True
        
        if ATTR_BRIGHTNESS in kwargs:
            self.coordinator.state[LightState.BRIGHTNESS] = kwargs[ATTR_BRIGHTNESS]
        if ATTR_EFFECT in kwargs:
            self.coordinator.state[LightState.EFFECT] = kwargs[ATTR_EFFECT]
            
        self.async_write_ha_state()

        # 2. Send commands in background
        if ATTR_BRIGHTNESS in kwargs:
            await self.coordinator.async_update_state(LightState.BRIGHTNESS, kwargs[ATTR_BRIGHTNESS])
        elif ATTR_EFFECT in kwargs:
            await self.coordinator.async_update_state(LightState.EFFECT, kwargs[ATTR_EFFECT])
        else:
            await self.coordinator.async_update_state(LightState.POWER, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn off the light instantly (Optimistic)."""
        self.coordinator.state[LightState.POWER] = False
        self.async_write_ha_state()
        
        await self.coordinator.async_update_state(LightState.POWER, False)
