from datetime import datetime

from src.infrastructure.persistence.mongo_device_repository import MongoDeviceRepository


class DeviceService:
    def __init__(self, repository: MongoDeviceRepository):
        self.repo = repository

    def get_all_devices(self):
        return self.repo.get_all()

    def create_device(self, device_entity):
        data = device_entity.to_dict() if hasattr(device_entity, 'to_dict') else device_entity
        
        data['created_at'] = datetime.now()
        if not data.get('status'):
            data['status'] = 'available'
            
        device_id = self.repo.add(data)
        data['id'] = device_id
        return data

    def get_inventory_report(self):
        devices = self.repo.get_all()
        return {
            "total": len(devices),
            "active": len([d for d in devices if d.get('status') == 'active'])
        }