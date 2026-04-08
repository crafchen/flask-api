from bson import ObjectId

class MongoRepository:
    def __init__(self, db, collection_name):
        self.collection = db[collection_name]

    def find_all(self, predicate=None):
        query = predicate or {}
        items = list(self.collection.find(query))
        for item in items:
            item['_id'] = str(item['_id'])  # Convert ObjectId sang string để JSON đọc được
        return items

    def find_one(self, predicate):
        item = self.collection.find_one(predicate)
        if item:
            item['_id'] = str(item['_id'])
        return item

    def add(self, data):
        result = self.collection.insert_one(data)
        return str(result.inserted_id)

    def update(self, id, data):
        self.collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        return True

    def any(self, predicate):
        return self.collection.count_documents(predicate, limit=1) > 0