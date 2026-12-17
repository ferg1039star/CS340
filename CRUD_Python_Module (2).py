from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """CRUD operations for Animal collection in MongoDB"""

    def __init__(self, username, password):
        # Connection Variables
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        # Initialize Connection 
        connection_string = f'mongodb://{USER}:{PASS}@{HOST}:{PORT}/?authSource=admin'
        self.client = MongoClient(connection_string)
        self.database = self.client[DB]
        self.collection = self.database[COL]

    def create(self, data):
        """Insert a document. Returns True on success, False on failure."""
        if data is not None and isinstance(data, dict):
            try:
                result = self.collection.insert_one(data)
                return result.acknowledged
            except Exception as e:
                print(f"Error during create: {e}")
                return False
        else:
            raise Exception("Nothing to save: data parameter is empty or not a dictionary")

    def read(self, query):
        """Query documents using find(). Returns a list or empty list."""
        if query is not None and isinstance(query, dict):
            try:
                cursor = self.collection.find(query)
                return list(cursor)
            except Exception as e:
                print(f"Error during read: {e}")
                return []
        else:
            return []
        
    def update(self, query, new_values):
        
        if query is not None and isinstance(query, dict) and new_values is not None:
            try:
                result = self.collection.update_many(query, new_values)
                return result.modified_count
            except Exception as e:
                print(f"Error during update: {e}")
                return 0
        else:
            raise Exception("Query or update values are invalid")
            
    def delete(self, query):

        if query is not None and isinstance(query, dict):
            try:
                result = self.collection.delete_many(query)
                return result.deleted_count
            except Exception as e:
                print(f"Error during delete: {e}")
                return 0
        else:
            raise Exception("Query is invalid")