from homeassistant.components.light import ColorMode, LightEntity, LightEntityFeature
from .const import DOMAIN, ANIMATIONS, ROUTE_POWER, ROUTE_BRIGHTNESS

async def async_setup_entry(hass, entry, async_add_entities):
    data = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([FluoraLightEntity(data["coordinator"], entry.entry_id)], True)

class FluoraLightEntity(LightEntity):
    _attr_has_entity_name = True
    _attr_name = "Power"
    _attr_color_mode = ColorMode.BRIGHTNESS
    _attr_supported_color_modes = {ColorMode.BRIGHTNESS}
    _attr_supported_features = LightEntityFeature.EFFECT
    _attr_effect_list = ANIMATIONS

    def __init__(self, coordinator, entry_id):
        self.coordinator = coordinator
        self._attr_unique_id = f"{entry_id}_light"
        # Link to the device info so it shows in the same card
        self._attr_device_info = coordinator.device_info 

    @property
    def is_on(self):
        # Path: engine -> isDisplaying -> value 
        return self.coordinator.data.get("engine", {}).get("isDisplaying", {}).get("value", False)

    @property
    def brightness(self):
        # Path: engine -> brightness -> value (scaled 0-255) 
        val = self.coordinator.data.get("engine", {}).get("brightness", {}).get("value", 1.0)
        return int(val * 255)

    async def async_turn_on(self, **kwargs):
        if "brightness" in kwargs:
            await self.coordinator.api.set_value(ROUTE_BRIGHTNESS, kwargs["brightness"] / 255)
        await self.coordinator.api.set_value(ROUTE_POWER, True)
        await self.coordinator.async_request_refresh()
