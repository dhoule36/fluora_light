from __future__ import annotations
from homeassistant.components.number import NumberEntity, NumberEntityDescription
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant import config_entries

from .const import DOMAIN, NUMBER_ENTITIES
from .entity import FluoraLightBaseEntity

async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: config_entries.ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Fluora number entities."""
    data = hass.data[DOMAIN][config_entry.entry_id]
    coordinator = data["coordinator"]
    api = data["api"]

    async_add_entities(
        [
            FluoraNumberEntity(coordinator, api, description)
            for description in NUMBER_ENTITIES
        ],
        True,
    )

class FluoraNumberEntity(FluoraLightBaseEntity, NumberEntity):
    """Representation of a Fluora number entity."""

    def __init__(self, coordinator, api, description):
        """Initialize the number entity."""
        super().__init__(coordinator, description)
        self._api = api
        self._route = description.key # Uses the key from const.py as the API route

    @property
    def native_value(self) -> float | None:
        """Return the state of the entity from the coordinator."""
        return self.coordinator.data.get(self.entity_description.key)

    async def async_set_native_value(self, value: float) -> None:
        """Update the value on the plant and the UI immediately."""
        # 1. Update the local coordinator data so the UI sees the change instantly
        self.coordinator.data[self.entity_description.key] = value
        
        # 2. Force the UI to refresh NOW
        self.async_write_ha_state()
        
        # 3. Send the command to the plant in the background
        # This prevents the UI from 'hanging' while waiting for the HTTP response
        await self._api.set_value(self._route, value)
