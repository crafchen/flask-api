import os
from flask import Flask
from flasgger import Swagger
from src.infrastructure.config import Config # Đảm bảo file config chứa CONN_STR của SQL Server
from src.infrastructure.persistence.repository_accessor import RepositoryAccessor
from src.core.services.production_service import ProductionService

def create_app():
    app = Flask(__name__)
    
    # 1. Load cấu hình từ Config class
    app.config.from_object(Config)

    # 2. Khởi tạo Swagger
    # Bạn có thể truyền app.config['SWAGGER'] vào nếu có cấu hình riêng
    swagger = Swagger(app)

    # 3. Setup SQL Server Connection
    # Lấy chuỗi kết nối từ Config (đã hướng dẫn ở các bước trước)
    sql_conn_str = app.config.get('CONN_STR')

    # 4. DI thủ công (Constructor Injection)
    # Lúc này RepositoryAccessor sẽ nhận chuỗi kết nối SQL thay vì 'db' object của Mongo
    uow = RepositoryAccessor(sql_conn_str)
    
    # Khởi tạo Service với Unit of Work mới
    service = ProductionService(uow)

    # 5. Gắn service vào app instance để các Blueprint truy cập được
    app.production_service = service

    # 6. Register Routes
    from src.api.v1.production_routes import production_bp
    app.register_blueprint(production_bp, url_prefix='/api/v1')

    # Lưu ý: Với SQL Server, Seeder nên được viết bằng script SQL 
    # hoặc một hàm riêng kiểm tra sự tồn tại của bảng/dữ liệu.
    
    return app