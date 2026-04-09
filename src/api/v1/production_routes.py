from flask import Blueprint, jsonify, request, current_app
from flasgger import swag_from

production_bp = Blueprint('production', __name__)

@production_bp.route('/exports', methods=['GET'])
@swag_from('docs/get_exports.yaml')
def get_exports():
    service = current_app.production_service
    
    # Lấy tham số từ URL, mặc định trang 1, mỗi trang 20 dòng
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
    except ValueError:
        return jsonify({"error": "Tham số page hoặc per_page phải là số nguyên"}), 400

    result = service.get_all_exports(page, per_page)
    return jsonify(result), 200

@production_bp.route('/exports/process', methods=['POST'])
def process():
    data = request.json
    service = current_app.production_service
    
    # Đổi 'code' và 'qty' theo JSON bạn gửi lên
    # Ví dụ JSON: {"sku": "SKU001", "quantity": 50}
    sku = data.get('sku')
    qty = data.get('quantity')
    
    if not sku or not qty:
        return jsonify({"error": "Thiếu thông tin sku hoặc quantity"}), 400

    res_id, error = service.process_export(sku, float(qty))
    
    if error:
        return jsonify({"error": error}), 400
        
    return jsonify({
        "status": "success",
        "message": "Xử lý xuất kho thành công",
        "export_id": str(res_id)
    }), 201