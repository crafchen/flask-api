# Biến số
COMPOSE=docker-compose

.PHONY: help build up down restart logs shell seed-clean

help: ## Hiển thị các lệnh hỗ trợ
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

build: ## Build lại các Docker images
	$(COMPOSE) build

up: ## Khởi động hệ thống (Chạy ngầm)
	$(COMPOSE) up -d

down: ## Dừng hệ thống
	$(COMPOSE) down

restart: ## Khởi động lại hệ thống
	$(COMPOSE) down && $(COMPOSE) up -d

logs: ## Xem log thời gian thực của Flask app
	$(COMPOSE) logs -f flask_app

seed-clean: ## Xóa sạch Database cũ và khởi động lại để Seeder chạy lại từ đầu
	$(COMPOSE) down -v
	$(COMPOSE) up -d --build
	@echo "Hệ thống đã được làm sạch và nạp lại dữ liệu mẫu!"

shell: ## Truy cập vào terminal bên trong container Flask
	docker exec -it flask_app /bin/bash

mongo-shell: ## Truy cập vào shell của MongoDB
	docker exec -it mongodb_db mongosh