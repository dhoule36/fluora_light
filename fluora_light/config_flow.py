from homeassistant import config_entries
import voluptuous as vol

class FluoraConfigFlow(config_entries.ConfigFlow, domain="fluora_light"):
    """Handle a config flow for Fluora Light."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="Fluora Plant", data=user_input)

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("hostname"): str,
                vol.Optional("port", default=1010): int,
            })
        )
