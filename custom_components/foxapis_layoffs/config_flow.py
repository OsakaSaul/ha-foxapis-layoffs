"""Ask for the employer name. No lookup here, to save the free daily lookups."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import CONF_COMPANY, DOMAIN


class FoxAPIsLayoffsConfigFlow(ConfigFlow, domain=DOMAIN):
    """Add a company to watch."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            company = " ".join(user_input[CONF_COMPANY].split())[:100]
            if len(company) < 3:
                errors["base"] = "too_short"
            else:
                await self.async_set_unique_id(company.casefold())
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title=company, data={CONF_COMPANY: company})
        return self.async_show_form(
            step_id="user", data_schema=vol.Schema({vol.Required(CONF_COMPANY): str}), errors=errors
        )
