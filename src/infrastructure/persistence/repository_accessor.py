from .mongo_repository import MongoRepository

class RepositoryAccessor:
    def __init__(self, db):
        self._db = db
        self._cache = {}

    def _get_repo(self, col_name):
        if col_name not in self._cache:
            self._cache[col_name] = MongoRepository(self._db, col_name)
        return self._cache[col_name]

    # Các bảng (Collections) trong database của bạn
    @property
    def st_annual_exports(self): return self._get_repo("STAnnualExports")
    
    @property
    def st_basic_stocks(self): return self._get_repo("STBasicStocks")
    
    @property
    def st_breakdown_lists(self): return self._get_repo("STBreakdownLists")