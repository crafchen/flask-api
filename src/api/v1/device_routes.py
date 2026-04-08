from flask import Blueprint, request, jsonify
from src.domain.device.services import DeviceService
from src.infrastructure.persistence.mongo_device_repository import MongoDeviceRepository
from src.infrastructure.config import Config
from src.domain.device.entities import Device
import geocoder

device_api = Blueprint('device_api', __name__)

repo = MongoDeviceRepository(Config.MONGO_URI, Config.DB_NAME)
service = DeviceService(repo)

@device_api.route('/devices', methods=['POST'])
def add_device():
    data = request.json
    new_device = Device(
        name=data['name'],
        type=data['type'],
        owner=data['owner']
    )
    saved = service.create_device(new_device)
    return jsonify(saved), 201

@device_api.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(service.get_all_devices()), 200

@device_api.route('/devices/report', methods=['GET'])
def get_report():
    return jsonify(service.get_inventory_report()), 200

@device_api.route('/devices/locations', methods=['GET'])
def get_locations():
    g = geocoder.ip('me')
    return jsonify({
        "latitude": g.lat,
        "longitude": g.lng,
        "city": g.city,
        "country": g.country,
        "address": g.address,
        "postal": g.postal,
        "state": g.state
    }), 200