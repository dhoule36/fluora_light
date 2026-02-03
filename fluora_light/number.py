from homeassistant.components.number import NumberEntity
from .const import DOMAIN, NUMBER_ENTITIES
from .entity import FluoraLightBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    data = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([FluoraNumberEntity(data["coordinator"], data["api"], desc) for desc in NUMBER_ENTITIES])

class FluoraNumberEntity(FluoraLightBaseEntity, NumberEntity):
    def __init__(self, coordinator, api, description):
        super().__init__(coordinator, description)
        self._api = api

    @property
    def native_value(self): return self.coordinator.state.get(self.entity_description.key)

    async def async_set_native_value(self, value):
        self.coordinator.state[self.entity_description.key] = value
        self.async_write_ha_state()
        await self._api.set_value("/state", {self.entity_description.key: value})
