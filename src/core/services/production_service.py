class ProductionService:
    def __init__(self, uow):
        self._uow = uow  # uow chính là RepositoryAccessor

    def get_all_exports(self):
        return self._uow.st_annual_exports.find_all()

    def process_export(self, product_code, quantity):
        # Logic nghiệp vụ ERP
        stock = self._uow.st_basic_stocks.find_one({"ProductCode": product_code})
        if not stock or stock['CurrentStock'] < quantity:
            return None, "Không đủ tồn kho"
        
        # Cập nhật kho và ghi log xuất
        self._uow.st_basic_stocks.update(stock['_id'], {"CurrentStock": stock['CurrentStock'] - quantity})
        new_id = self._uow.st_annual_exports.add({"ProductCode": product_code, "Qty": quantity})
        return new_id, None