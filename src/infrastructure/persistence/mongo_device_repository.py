from .base_repository import BaseRepository

class MongoDeviceRepository(BaseRepository):
    def __init__(self, uri, db_name):
        # Gọi hàm khởi tạo của Cha và truyền tên "devices" vào
        super().__init__(uri, db_name, "devices")