from homeassistant.components.number import NumberEntity
from .const import DOMAIN, NUMBER_ENTITIES

async def async_setup_entry(hass, entry, async_add_entities):
    data = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([FluoraNumberEntity(data["coordinator"], desc) for desc in NUMBER_ENTITIES])

class FluoraNumberEntity(NumberEntity):
    def __init__(self, coordinator, description):
        self.coordinator = coordinator
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.entry_id}_{description.key}"
        self._attr_device_info = coordinator.device_info
        self._attr_native_min_value = 0.0
        self._attr_native_max_value = 1.0
        self._attr_native_step = 0.01

    @property
    def native_value(self):
        # These are nested in engine -> manualMode -> dashboard 
        dashboard = self.coordinator.data.get("engine", {}).get("manualMode", {}).get("dashboard", {})
        # Use the route ID as the key to find the value
        key = self.entity_description.key.replace("/", "")
        return dashboard.get(key, {}).get("value", 0.5)

    async def async_set_native_value(self, value):
        await self.coordinator.api.set_value(self.entity_description.key, value)
        await self.coordinator.async_request_refresh()
