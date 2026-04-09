class ProductionService:
    def __init__(self, uow):
        self._uow = uow  # RepositoryAccessor kết nối SQL Server

    def get_all_exports(self, page=1, per_page=20):
        # Bạn có thể thêm logic nghiệp vụ lọc dữ liệu ở đây
        return self._uow.st_annual_exports.get_paged(page, per_page)

    def process_export(self, sku_code, quantity):
        """
        Logic ERP: Kiểm tra tồn kho từ bảng STBasicStocks và trừ kho
        """
        # 1. Tìm thông tin kho bằng SKU/MatCD
        # Giả sử repository có hàm find_by_code
        stock = self._uow.st_basic_stocks.find_by_code(sku_code)
        
        if not stock:
            return None, "Sản phẩm không tồn tại trong hệ thống"
        
        # Lưu ý: Thuộc tính trong model của bạn là 'Qty'
        current_qty = float(stock.get('Qty', 0))
        
        if current_qty < quantity:
            return None, f"Không đủ tồn kho (Hiện có: {current_qty})"
        
        # 2. Thực hiện trừ kho (Update)
        new_qty = current_qty - quantity
        self._uow.st_basic_stocks.update_qty(stock['ID'], new_qty)
        
        # 3. Ghi log vào bảng STAnnualExports
        export_data = {
            "SKUCode": sku_code,
            "QtyPCS": quantity,
            "Year": "2024", # Hoặc lấy date.today().year
            "Remarks": "Exported from Web API"
        }
        new_id = self._uow.st_annual_exports.add(export_data)
        
        return new_id, None
    
    # insert breakdown, insert basic stock, insert basic stock DUs, insert basic stock DUGI, insert breakdown list, insert breakdown list DUGI
    def insert_st_breakdown_list(self, year):
        try:
            data_list = self._uow.st_annual_exports.get_export_with_mappings(year)
            
            results_to_insert = []

            for item in data_list:
                if item['FileName'] and item['FolderName']:
                    full_path = os.path.join(item['FolderName'], item['FileName'])
                    
                    breakdown_data = self.get_breakdown_from_excel(full_path, item['ID'])

                    if breakdown_data:
                        sum_sam_excel = sum(x['SAM'] for x in breakdown_data)
                        layout_eff = item['LayoutBalEff'] if item['LayoutBalEff'] is not None else 1

                        for op in breakdown_data:
                            real_sam = (item['SAM'] * 60) * (op['SAM'] / sum_sam_excel) * layout_eff
                            
                            results_to_insert.append({
                                "ID": item['ID'],
                                "PartsName": op.get('PartsName'),
                                "OperationDesc": op.get('OperationDesc'),
                                "SAM": op['SAM'],
                                "RealSAM": real_sam
                            })

            # 4. Insert dữ liệu vào STBreakdownLists
            if results_to_insert:
                self._uow.st_breakdown_lists.add_multiple(results_to_insert)

            return {"status": "success", "message": f"Processed for year {year}"}, 200

        except Exception as e:
            return {"status": "error", "message": str(e)}, 500

