"""Date of the newest layoff notice among the matches."""

from __future__ import annotations

from datetime import date
from typing import Any

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import latest_date
from .const import DISCLAIMER
from .coordinator import LayoffCoordinator


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    async_add_entities([LatestNoticeSensor(entry.runtime_data, entry.entry_id)])


class LatestNoticeSensor(CoordinatorEntity[LayoffCoordinator], SensorEntity):
    """Newest matching notice date. Empty when no record matched."""

    _attr_device_class = SensorDeviceClass.DATE
    _attr_icon = "mdi:briefcase-remove-outline"

    def __init__(self, coordinator: LayoffCoordinator, entry_id: str) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry_id}_latest_notice"
        self._attr_name = f"{coordinator.company} latest layoff notice"

    @property
    def native_value(self) -> date | None:
        if not self.coordinator.data:
            return None
        value = latest_date(self.coordinator.data["matches"])
        return date.fromisoformat(value) if value else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        data = self.coordinator.data or {}
        return {
            "matches": data.get("matches", []),
            "more_matches_exist": data.get("more"),
            "free_lookups_left_today": data.get("lookups_left"),
            "disclaimer": DISCLAIMER,
        }
