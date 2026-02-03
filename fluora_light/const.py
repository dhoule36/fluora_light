"""Constants for the Fluora Light integration."""
import logging

DOMAIN = "fluora_light"
LOGGER = logging.getLogger(__package__)

CONF_HOSTNAME = "hostname"
CONF_PORT = "port"
DEFAULT_PORT = 1010

# API Routes
ROUTE_STATE = "/state"
ROUTE_SETTINGS = "/settings"

# Light States
class LightState:
    POWER = "power"
    BRIGHTNESS = "brightness"
    EFFECT = "effect"

# This is the list your number.py was looking for
from homeassistant.components.number import NumberEntityDescription
from homeassistant.components.switch import SwitchEntityDescription

NUMBER_ENTITIES = [
    NumberEntityDescription(key="color", name="Color"),
    NumberEntityDescription(key="hue", name="Hue"),
    NumberEntityDescription(key="saturation", name="Saturation"),
    NumberEntityDescription(key="size", name="Size"),
    NumberEntityDescription(key="speed", name="Speed"),
]

SWITCH_ENTITIES = [
    SwitchEntityDescription(key="light_sensor", name="Light Sensor"),
    SwitchEntityDescription(key="notifications", name="Notifications"),
]

EFFECT_LIST = [
    "Arctic", "Autumn", "Borealis", "Campfire", "Candy", "Deepspace",
    "Fairytale", "Firefly", "Gala", "Glow", "Horizon", "Jungle",
    "Lotus", "Neon", "Ocean", "Orbit", "Pastel", "Rainbow",
    "Saffron", "Sakura", "Solar", "Starlight", "Sunset", "Tropical"
]
