
import os
from flask import Flask
from flask_restful import Api, Resource
from pymongo import MongoClient

app = Flask(__name__)
api = Api(app)

# Connect to MongoDB
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/"
)

client = MongoClient(MONGO_URI)

# Database and collection
db = client["visitor_database"]
collection = db["visits"]


# Visitor Counter Resource
class Visits(Resource):

    def get(self):

        # Increment visitor count.
        collection.update_one(
            {"_id": "visitor_counter"},
            {"$inc": {"user_count": 1}},
            upsert=True
        )

        # Fetch updated document
        document = collection.find_one(
            {"_id": "visitor_counter"}
        )

        # Return visitor count
        return {
            "message": "Welcome to RNS",
            "user_count": document["user_count"]
        }, 200


# Register API route
api.add_resource(Visits, "/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
