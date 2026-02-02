from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.const import Platform  # Added this
from .coordinator import LightCoordinator
from .api import FluoraAPI  # Added this (Make sure you still do Step 5 to create api.py!)

from .const import *
import logging

LOGGER = logging.getLogger(__name__)

# Updated this list to include the new platforms
PLATFORMS = [
    Platform.LIGHT,
    Platform.SELECT,
    Platform.NUMBER,
    Platform.SWITCH,
    Platform.BUTTON,
]

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up from a config entry."""
    LOGGER.debug("Config Entry Setup started")

    hass.data.setdefault(DOMAIN, {})
    
    # 1. Initialize the API
    api = FluoraAPI(entry.data["host"]) # Assumes "host" is used in your config flow
    
    # 2. Setup the coordinator (keeping your existing structure)
    coordinator = LightCoordinator(hass, entry.entry_id, entry.data)
    
    # 3. Store both in hass.data so the new platforms can find them
    hass.data[DOMAIN][entry.entry_id] = {
        "coordinator": coordinator,
        "api": api
    }

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_async_update_listener))

    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok

async def _async_update_listener(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Handle options update."""
    # Adjusted to account for the new dictionary structure
    data = hass.data[DOMAIN][entry.entry_id]
    instance = data["coordinator"]
    if entry.title != instance.name:
        await hass.config_entries.async_reload(entry.entry_id)
