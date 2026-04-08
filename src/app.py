from flask import Flask
from src.api.v1.device_routes import device_api
from src.infrastructure.config import Config

def create_app():
    app = Flask(__name__)
    
    # Đăng ký route v1
    app.register_blueprint(device_api, url_prefix='/api/v1')

    @app.route('/health')
    def health():
        return {"status": "healthy"}, 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)