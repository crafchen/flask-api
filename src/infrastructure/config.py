import os

class Config:
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongodb_db:27017/")
    
    # Tên Database
    DB_NAME = os.getenv("ERP", "ERP_DB")
    
    # Các cấu hình khác nếu cần (Ví dụ: Secret Key cho Token)
    SECRET_KEY = os.getenv("SECRET_KEY", "erp-secret-key-123")
    
    DEBUG = os.getenv("DEBUG", "True") == "True"

    SQL_SERVER = os.getenv("SQL_SERVER", "192.168.1.87")
    SQL_DB = os.getenv("SQL_DB", "PARKERP_BSDU")
    SQL_USER = os.getenv("SQL_USER", "sa")
    SQL_PWD = os.getenv("SQL_PWD", "123456")

    # Chuỗi kết nối ODBC
    CONN_STR = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DB};"
        f"UID={SQL_USER};"
        f"PWD={SQL_PWD}"
    )

    SWAGGER = {
        'title': 'ERP Production API',
        'uiversion': 3,
        'version': '1.0.0',
        'description': 'Hệ thống quản lý sản xuất',
        'specs_route': '/swagger/'  
    }