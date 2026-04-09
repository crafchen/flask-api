from .sql_repository import SqlRepository

class RepositoryAccessor:
    def __init__(self, conn_str):
        # 1. Bảng Xuất khẩu hàng năm
        self.st_annual_exports = SqlRepository(conn_str, "STAnnualExports", pk_name="ID")
        
        # 2. Danh sách Nhập kho (DUGI)
        self.st_basic_stock_dugi_lists = SqlRepository(conn_str, "STBasicStockDUGI_Lists", pk_name="BasicStockDUGINo")
        
        # 3. Danh sách Đơn vị Stock (DUs)
        self.st_basic_stock_dus = SqlRepository(conn_str, "STBasicStockDUs", pk_name="ID")
        
        # 4. Bảng Tồn kho cơ bản
        self.st_basic_stocks = SqlRepository(conn_str, "STBasicStocks", pk_name="ID")
        
        # 5. Bảng Chi tiết Breakdown (SAM)
        self.st_breakdown_lists = SqlRepository(conn_str, "STBreakdownLists", pk_name="BreakdownNo")
        
        # 6. Quản lý File Breakdown
        self.st_breakdown_sheet_file_names = SqlRepository(conn_str, "STBreakdownSheetFileNames", pk_name="ID")

    
        