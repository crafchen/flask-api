from flask import Flask
from flasgger import Swagger
from src.infrastructure.config import Config
from src.infrastructure.persistence.seeder import seed_database
from pymongo import MongoClient
from src.infrastructure.persistence.repository_accessor import RepositoryAccessor
from src.core.services.production_service import ProductionService

def create_app():
    app = Flask(__name__)

    # 1. Setup Mongo
    app.config.from_object(Config)
    client = MongoClient(app.config['MONGO_URI'])
    db = client[app.config['DB_NAME']]

    # 2. Seed dữ liệu mẫu (Chỉ chạy lần đầu)
    # seed_database(db)

    swagger = Swagger(app)

    # 2. DI thủ công (Constructor Injection)
    uow = RepositoryAccessor(db)
    service = ProductionService(uow)

    # 3. Gắn vào app để dùng ở Blueprint
    app.production_service = service

    # 4. Register Routes
    from src.api.v1.production_routes import production_bp
    app.register_blueprint(production_bp, url_prefix='/api/v1')

    return app