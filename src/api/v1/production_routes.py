from flask import Blueprint, jsonify, request, current_app
from flasgger import swag_from

production_bp = Blueprint('production', __name__)

@production_bp.route('/exports', methods=['GET'])
@swag_from('docs/get_exports.yaml')
def get_exports():
    # Lấy service từ app instance
    service = current_app.production_service
    return jsonify(service.get_all_exports()), 200

@production_bp.route('/exports/process', methods=['POST'])
def process():
    data = request.json
    service = current_app.production_service
    res_id, error = service.process_export(data['code'], data['qty'])
    
    if error:
        return jsonify({"error": error}), 400
    return jsonify({"id": res_id}), 201