from homeassistant.components.light import ColorMode, LightEntity, LightEntityFeature, LightEntityDescription
from .const import DOMAIN, EFFECT_LIST, LightState
from .entity import FluoraLightBaseEntity

async def async_setup_entry(hass, entry, async_add_entities):
    data = hass.data[DOMAIN][entry.entry_id]
    coordinator = data["coordinator"]
    
    # We pass the entry_id as a unique base to ensure it links to the device
    async_add_entities([FluoraLightEntity(coordinator, entry.entry_id)], True)

class FluoraLightEntity(FluoraLightBaseEntity, LightEntity):
    _attr_has_entity_name = True
    _attr_color_mode = ColorMode.BRIGHTNESS
    _attr_supported_color_modes = {ColorMode.BRIGHTNESS}
    _attr_supported_features = LightEntityFeature.EFFECT

    def __init__(self, coordinator, description):
        super().__init__(coordinator, description)
        self._attr_effect_list = EFFECT_LIST

    @property
    def is_on(self): return self.coordinator.state.get(LightState.POWER, False)
    
    @property
    def brightness(self): return self.coordinator.state.get(LightState.BRIGHTNESS)

    async def async_turn_on(self, **kwargs):
        self.coordinator.state[LightState.POWER] = True
        self.async_write_ha_state()
        await self.coordinator.async_update_state(LightState.POWER, True)

    async def async_turn_off(self, **kwargs):
        self.coordinator.state[LightState.POWER] = False
        self.async_write_ha_state()
        await self.coordinator.async_update_state(LightState.POWER, False)
