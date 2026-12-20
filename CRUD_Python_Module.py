
# CS 340 Module Four Milestone
# CRUD Python Module
# Create and Read operations for the AAC MongoDB database

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Provides reusable MongoDB create and read functionality."""

    def __init__(self, username, password):
        # Connect to the AAC MongoDB database.
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000
        )

        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert a document and return True or False."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except (PyMongoError, TypeError, ValueError) as error:
            print("Create error:", error)
            return False

    def read(self, query):
        """Find matching documents and return them as a list."""
        if not isinstance(query, dict):
            return []

        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except (PyMongoError, TypeError, ValueError) as error:
            print("Read error:", error)
            return []
