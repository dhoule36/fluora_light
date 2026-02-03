"""Constants for the Fluora Light integration."""
import logging
from homeassistant.components.number import NumberEntityDescription
from homeassistant.components.switch import SwitchEntityDescription

DOMAIN = "fluora_light"
LOGGER = logging.getLogger(__package__)

CONF_HOSTNAME = "hostname"
CONF_PORT = "port"
DEFAULT_PORT = 1010

# API Routes
ROUTE_STATE = "/state"
ROUTE_SETTINGS = "/settings"
ROUTE_REBOOT = "/reboot"
ROUTE_RESET = "/reset"
ROUTE_CHECK_UPDATE = "/update/check"
ROUTE_EXECUTE_UPDATE = "/update/install"
ROUTE_NOTIFY_SUCCESS = "/notify/success"
ROUTE_NOTIFY_FAILURE = "/notify/failure"
ROUTE_ACTIVE_ANIMATION = "/state"

# Animation & State Constants
EFFECT_AUTO = "Arctic" 
EFFECT_LIST = ["Arctic", "Autumn", "Borealis", "Campfire", "Candy", "Deepspace", "Fairytale", "Firefly", "Gala", "Glow", "Horizon", "Jungle", "Lotus", "Neon", "Ocean", "Orbit", "Pastel", "Rainbow", "Saffron", "Sakura", "Solar", "Starlight", "Sunset", "Tropical"]
ANIMATIONS = EFFECT_LIST  # Added this to fix your latest error

class LightState:
    POWER = "power"
    BRIGHTNESS = "brightness"
    EFFECT = "effect"

# Entity Descriptions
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
