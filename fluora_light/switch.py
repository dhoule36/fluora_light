"""Switch platform for Fluora."""
from __future__ import annotations

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant import config_entries

from .const import DOMAIN, SWITCH_ENTITIES
from .entity import FluoraLightBaseEntity

async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: config_entries.ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora switch entities."""
    data = hass.data[DOMAIN][config_entry.entry_id]
    coordinator = data["coordinator"]
    api = data["api"]

    async_add_entities(
        [
            FluoraSwitchEntity(coordinator, api, description)
            for description in SWITCH_ENTITIES
        ],
        True,
    )


class FluoraSwitchEntity(FluoraLightBaseEntity, SwitchEntity):
    """Representation of a Fluora switch entity."""

    def __init__(self, coordinator, api, description: SwitchEntityDescription) -> None:
        """Initialize the switch."""
        super().__init__(coordinator, description)
        self._api = api
        self._route = description.key

    @property
    def is_on(self) -> bool:
        """Return the state of the switch from the coordinator."""
        # Using .get() prevents KeyError crashes if state is missing
        return self.coordinator.data.get(self.entity_description.key, False)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn the switch on instantly (Optimistic)."""
        # Update local data and UI immediately
        self.coordinator.data[self.entity_description.key] = True
        self.async_write_ha_state()
        
        # Send to API in background
        await self._api.set_value(self._route, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn the switch off instantly (Optimistic)."""
        # Update local data and UI immediately
        self.coordinator.data[self.entity_description.key] = False
        self.async_write_ha_state()
        
        # Send to API in background
        await self._api.set_value(self._route, False)
