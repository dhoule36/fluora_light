"""Constants for the Fluora Light integration."""
import logging
from homeassistant.components.number import NumberEntityDescription
from homeassistant.components.switch import SwitchEntityDescription

DOMAIN = "fluora_light"
LOGGER = logging.getLogger(__package__)

CONF_HOSTNAME = "hostname"
CONF_PORT = "port"
DEFAULT_PORT = 1010

# API Routes used by the plant
ROUTE_STATE = "/state"
ROUTE_SETTINGS = "/settings"

# These keys must match the JSON keys the plant expects
class LightState:
    POWER = "power"
    BRIGHTNESS = "brightness"
    EFFECT = "effect"

# This is what number.py was missing
NUMBER_ENTITIES = [
    NumberEntityDescription(key="color", name="Color"),
    NumberEntityDescription(key="hue", name="Hue"),
    NumberEntityDescription(key="saturation", name="Saturation"),
    NumberEntityDescription(key="size", name="Size"),
    NumberEntityDescription(key="speed", name="Speed"),
]

# This is what switch.py needs
SWITCH_ENTITIES = [
    SwitchEntityDescription(key="light_sensor", name="Light Sensor"),
    SwitchEntityDescription(key="notifications", name="Notifications"),
]
EFFECT_AUTO = "Rainbow" # Or whichever effect you want as the default
EFFECT_LIST = [
    "Arctic", "Autumn", "Borealis", "Campfire", "Candy", "Deepspace",
    "Fairytale", "Firefly", "Gala", "Glow", "Horizon", "Jungle",
    "Lotus", "Neon", "Ocean", "Orbit", "Pastel", "Rainbow",
    "Saffron", "Sakura", "Solar", "Starlight", "Sunset", "Tropical"
]
