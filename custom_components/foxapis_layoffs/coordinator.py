"""Daily refresh for one watched company."""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import LookupFailed, search
from .const import CONF_COMPANY, DOMAIN, UPDATE_HOURS

_LOGGER = logging.getLogger(__name__)


class LayoffCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Fetch the notices for one company once a day."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(
            hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=timedelta(hours=UPDATE_HOURS)
        )
        self.company: str = entry.data[CONF_COMPANY]

    async def _async_update_data(self) -> dict[str, Any]:
        try:
            return await search(async_get_clientsession(self.hass), self.company)
        except LookupFailed as err:
            raise UpdateFailed(str(err)) from err
