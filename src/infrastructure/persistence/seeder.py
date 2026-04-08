from datetime import datetime, timedelta
import random

def seed_database(db):
    """Đổ nhiều dữ liệu mẫu cho hệ thống ERP"""
    
    if db["STBasicStocks"].count_documents({}) == 0:
        stocks = [
            {"ProductCode": "P001", "ProductName": "Thép cuộn cán nóng", "CurrentStock": 2500, "Unit": "Tấn", "Warehouse": "Kho A"},
            {"ProductCode": "P002", "ProductName": "Ống nhựa HDPE D110", "CurrentStock": 8000, "Unit": "Mét", "Warehouse": "Kho B"},
            {"ProductCode": "P003", "ProductName": "Sơn tĩnh điện Jotun", "CurrentStock": 120, "Unit": "Thùng", "Warehouse": "Kho A"},
            {"ProductCode": "P004", "ProductName": "Xi măng Hà Tiên", "CurrentStock": 450, "Unit": "Bao", "Warehouse": "Kho C"},
            {"ProductCode": "P005", "ProductName": "Gạch men 60x60", "CurrentStock": 3200, "Unit": "Viên", "Warehouse": "Kho B"},
            {"ProductCode": "P006", "ProductName": "Dây cáp điện Cadivi", "CurrentStock": 1500, "Unit": "Cuộn", "Warehouse": "Kho C"},
        ]
        db["STBasicStocks"].insert_many(stocks)
        print(">>> [SEED] Đã nạp 6 mặt hàng vào Kho.")

    if db["STAnnualExports"].count_documents({}) == 0:
        product_codes = ["P001", "P002", "P003", "P004", "P005"]
        exports = []
        
        for i in range(20):
            year = random.choice([2023, 2024])
            month = random.randint(1, 12)
            day = random.randint(1, 28)
            
            exports.append({
                "ProductCode": random.choice(product_codes),
                "Quantity": random.randint(50, 500),
                "Year": year,
                "ExportDate": datetime(year, month, day),
                "Status": random.choice(["Completed", "In-Progress", "Shipped"]),
                "Customer": f"Đối tác khách hàng {random.randint(1, 10)}"
            })
        
        db["STAnnualExports"].insert_many(exports)
        print(">>> [SEED] Đã nạp 20 lịch sử xuất kho mẫu.")

    if db["STBreakdownLists"].count_documents({}) == 0:
        breakdowns = [
            {"StockId": "P003", "Reason": "Vỏ thùng bị móp méo", "ReportDate": datetime.now() - timedelta(days=5), "Quantity": 2},
            {"StockId": "P005", "Reason": "Bể vỡ trong quá trình bốc xếp", "ReportDate": datetime.now() - timedelta(days=2), "Quantity": 15},
            {"StockId": "P002", "Reason": "Lỗi sản xuất - nứt ống", "ReportDate": datetime.now() - timedelta(days=10), "Quantity": 5},
        ]
        db["STBreakdownLists"].insert_many(breakdowns)
        print(">>> [SEED] Đã nạp 3 báo cáo hư hỏng.")