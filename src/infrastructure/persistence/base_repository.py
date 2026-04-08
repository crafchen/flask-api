from pymongo import MongoClient
from bson import ObjectId
from typing import List, Optional, Generic, TypeVar

T = TypeVar('T')

class BaseRepository(Generic[T]):
    def __init__(self, uri: str, db_name: str, collection_name: str):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        self.collection = self.db[collection_name]

    def add(self, entity_dict: dict) -> str:
        result = self.collection.insert_one(entity_dict)
        return str(result.inserted_id)

    def get_all(self) -> List[dict]:
        results = list(self.collection.find())
        for item in results:
            if '_id' in item:
                item['id'] = str(item.pop('_id'))
        return results

    def get_by_id(self, id: str) -> Optional[dict]:
        return self.collection.find_one({"_id": ObjectId(id)})

    def update(self, id: str, entity_dict: dict) -> bool:
        result = self.collection.update_one(
            {"_id": ObjectId(id)}, 
            {"$set": entity_dict}
        )
        return result.modified_count > 0

    def delete(self, id: str) -> bool:
        result = self.collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0

    def find(self, query: dict) -> List[dict]:
        return list(self.collection.find(query))