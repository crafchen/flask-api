import os

class Config:
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongodb_db:27017/")
    
    # Tên Database
    DB_NAME = os.getenv("ERP", "ERP_DB")
    
    # Các cấu hình khác nếu cần (Ví dụ: Secret Key cho Token)
    SECRET_KEY = os.getenv("SECRET_KEY", "erp-secret-key-123")
    
    DEBUG = os.getenv("DEBUG", "True") == "True"

    SWAGGER = {
        'title': 'ERP Production API',
        'uiversion': 3,
        'version': '1.0.0',
        'description': 'Hệ thống quản lý sản xuất',
        'specs_route': '/swagger/'  
    }