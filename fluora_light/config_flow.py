import voluptuous as vol
from homeassistant import config_entries
from .const import DOMAIN, CONF_HOSTNAME, CONF_PORT, DEFAULT_PORT

class FluoraConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Fluora Light."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Handle the initial setup step."""
        if user_input is not None:
            # We force a name so the coordinator doesn't crash
            user_input["name"] = "Fluora Plant"
            return self.async_create_entry(
                title=f"Fluora ({user_input[CONF_HOSTNAME]})", 
                data=user_input
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_HOSTNAME): str,
                vol.Optional(CONF_PORT, default=DEFAULT_PORT): int,
            }),
        )
