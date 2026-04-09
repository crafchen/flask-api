import pyodbc

class SqlRepository:
    def __init__(self, conn_str, table_name, pk_name="ID"):
        self.conn_str = conn_str
        self.table_name = table_name
        self.pk_name = pk_name

    def _get_conn(self):
        return pyodbc.connect(self.conn_str)

    def get_all(self):
        with self._get_conn() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.table_name}")
            columns = [column[0] for column in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def find_by_code(self, code_column, code_value):
        with self._get_conn() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.table_name} WHERE {code_column} = ?", (code_value,))
            row = cursor.fetchone()
            if row:
                columns = [column[0] for column in cursor.description]
                return dict(zip(columns, row))
            return None

    def add(self, data):
        with self._get_conn() as conn:
            cursor = conn.cursor()
            columns = ", ".join(data.keys())
            placeholders = ", ".join(["?" for _ in data])
            sql = f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholders})"
            cursor.execute(sql, list(data.values()))
            conn.commit()
            # Lấy ID vừa chèn (dành cho SQL Server)
            cursor.execute("SELECT @@IDENTITY")
            return cursor.fetchone()[0]

    def update_qty(self, id_value, new_qty, qty_column="Qty"):
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {self.table_name} SET {qty_column} = ? WHERE {self.pk_name} = ?"
            cursor.execute(sql, (new_qty, id_value))
            conn.commit()
            return cursor.rowcount
    
    # Bạn có thể thêm các hàm helper tại đây nếu cần truy vấn join nhiều bảng
    def get_paged(self, page_number, page_size):
        """
        page_number: Trang hiện tại (bắt đầu từ 1)
        page_size: Số bản ghi mỗi trang
        """
        offset = (page_number - 1) * page_size
        
        with self._get_conn() as conn:
            cursor = conn.cursor()
            # Bắt buộc phải có ORDER BY khi dùng OFFSET/FETCH
            sql = f"""
                SELECT * FROM {self.table_name}
                ORDER BY {self.pk_name} DESC
                OFFSET ? ROWS
                FETCH NEXT ? ROWS ONLY
            """
            cursor.execute(sql, (offset, page_size))
            columns = [column[0] for column in cursor.description]
            data = [dict(zip(columns, row)) for row in cursor.fetchall()]
            
            # Lấy tổng số dòng để tính tổng số trang ở Frontend
            cursor.execute(f"SELECT COUNT(*) FROM {self.table_name}")
            total_count = cursor.fetchone()[0]
            
            return {
                "items": data,
                "total_count": total_count,
                "page": page_number,
                "page_size": page_size
            }
        
    def get_export_with_mappings(self, year):
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = f"""
                SELECT e.*, s.MatCD, s.Qty
                FROM {self.table_name} e
                JOIN STBasicStocks s ON e.SKUCode = s.MatCD
                WHERE e.Year = ?
            """
            cursor.execute(sql, (year,))
            columns = [column[0] for column in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]