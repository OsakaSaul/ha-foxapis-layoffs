"""FoxAPIs Layoff Watch."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .coordinator import LayoffCoordinator

PLATFORMS = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up one watched company."""
    coordinator = LayoffCoordinator(hass, entry)
    # A failed first lookup leaves the sensor unavailable until the next daily run,
    # instead of retrying setup and using up the free daily lookups.
    await coordinator.async_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Remove one watched company."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
