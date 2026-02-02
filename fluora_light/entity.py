"""Base entity class for Fluora Light integration."""
from homeassistant.helpers.entity import EntityDescription
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import LightCoordinator


class FluoraLightBaseEntity(CoordinatorEntity[LightCoordinator]):
    """Fluora Light base entity class."""

    def __init__(self, coordinator: LightCoordinator, description: EntityDescription):
        super().__init__(coordinator)

        # self.coordinator.device_id is the entry_id we passed in coordinator.py
        self._attr_name = f"{self.coordinator.name} {description.name}"
        self._attr_unique_id = f"{self.coordinator.device_id}_{description.key}"
        
        # Aligns the Light with the Select, Number, and Switch entities
        self._attr_device_info = {
            "identifiers": {(DOMAIN, self.coordinator.device_id)},
            "name": self.coordinator.name,
            "manufacturer": "Fluora",
            "model": "Fluora Plant",
        }
