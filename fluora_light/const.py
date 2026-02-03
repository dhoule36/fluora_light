"""Constants for the Fluora Light integration."""
import logging
from homeassistant.components.number import NumberEntityDescription
from homeassistant.components.switch import SwitchEntityDescription

DOMAIN = "fluora_light"
LOGGER = logging.getLogger(__package__)

CONF_HOSTNAME = "hostname"
CONF_PORT = "port"
DEFAULT_PORT = 1010

# Correct routes identified from your Fluora-Config.txt
ROUTE_STATE = "/" # The root often returns the full JSON provided
ROUTE_BRIGHTNESS = "/Uv7aMFw5P2lX"  # 
ROUTE_POWER = "/SyYOTiXjQBjW"       # 
ROUTE_REBOOT = "/iwaaMNQyT9lM"      # 
ROUTE_ANIMATION_INDEX = "/tdU63ENxy4UG" # [cite: 20]

# Animation list from your specific device 
ANIMATIONS = [
    "LeafSwirl", "Snakes", "LeafEQ ♪", "StemEQ ♪", "HueEQ ♪", 
    "BoomClap ♪", "HueCycle", "Rainbow", "RainbowSwirl", 
    "RainbowBloom", "Twinkle", "LeafFade", "StemFade", 
    "SolidColor", "Sweep", "Pulse"
]

# Mapping sliders to their correct routes from your dashboard 
NUMBER_ENTITIES = [
    NumberEntityDescription(key="/VdV1IeK61BuM", name="Color"), # [cite: 17]
    NumberEntityDescription(key="/Vd72e0D61BuM", name="Speed"), # [cite: 18]
    NumberEntityDescription(key="/Vd7XP0X61BuM", name="Size"),  # [cite: 19]
]
