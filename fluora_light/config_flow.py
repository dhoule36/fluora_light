from __future__ import annotations
import voluptuous as vol
from homeassistant import config_entries
# Hardcoding the domain here as a fallback to fix the "Invalid Handler" error
DOMAIN = "fluora_light"

class FluoraConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Fluora Light."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Handle the initial step."""
        if user_input is not None:
            return self.async_create_entry(
                title=f"Fluora ({user_input['hostname']})", 
                data=user_input
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("hostname"): str,
                vol.Optional("port", default=1010): int,
            })
        )
