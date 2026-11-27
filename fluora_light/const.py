import logging
from homeassistant.const import Platform

LOGGER = logging.getLogger(__package__)

DOMAIN = "fluora_light"
CONF_NAME = "name"
CONF_HOSTNAME = "hostname"
CONF_PORT = "port"

DEFAULT_NAME = "Fluora Light"
DEFAULT_PORT = 5683
DEFAULT_FALLBACK_IP = "192.168.86.41"
COAP_PARAMETER_PATH = "parameter"
COAP_PROTOCOL_VERSION = "1.1"

PLATFORMS = [Platform.LIGHT]

# Configuration Constants
CONF_ACTION = "action"
CONF_ADD_DEVICE = "add_device"
CONF_EDIT_DEVICE = "edit_device"
CONF_REMOVE_DEVICE = "remove_device"

# Defaults
DEFAULT_SCAN_INTERVAL: int = 300  # Seconds
DEFAULT_SCAN_INTERVAL_FAST: int = 5  # Seconds

CONF_SCAN_INTERVAL: str = "scan_interval"
CONF_SCAN_INTERVAL_FAST: str = "scan_interval_fast"

EFFECT_AUTO = "Auto"
EFFECT_RED = "Red"
EFFECT_ORANGE = "Orange"
EFFECT_GREEN = "Green"
EFFECT_BLUE = "Blue"
EFFECT_PURPLE = "Purple"
EFFECT_YELLOW = "Yellow"
EFFECT_WHITE = "White"
EFFECT_PARTY = "Party"
EFFECT_CHILL = "Chill"
EFFECT_FOCUS = "Focus"
EFFECT_BEDTIME = "Bedtime"
EFFECT_AWAKEN = "Awaken"

COLOR_EFFECTS = [
    EFFECT_RED,
    EFFECT_GREEN,
    EFFECT_BLUE,
    EFFECT_YELLOW,
    EFFECT_ORANGE,
    EFFECT_PURPLE,
]
SCENE_EFFECTS = [
    EFFECT_PARTY,
    EFFECT_CHILL,
    EFFECT_FOCUS,
    EFFECT_BEDTIME,
    EFFECT_AWAKEN,
]
EFFECT_LIST = COLOR_EFFECTS + SCENE_EFFECTS + [EFFECT_AUTO, EFFECT_WHITE]

# Captured CoAP parameter IDs from the Fluora app
PARAM_ID_POWER: str = "phnzVG"
PARAM_ID_BRIGHTNESS: str = "vChKsv"
PARAM_ID_SATURATION: str = "ZBnNm5"
PARAM_ID_MODE: str = "engine.mode"

# Mode values for engine.mode
MODE_AUTO: int = 0
MODE_MANUAL: int = 2