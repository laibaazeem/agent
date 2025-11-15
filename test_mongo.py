from pymongo import MongoClient

# connect to MongoDB running in Docker
client = MongoClient("mongodb://localhost:27017/")

# list databases
print("Databases:", client.list_database_names())

# create/use test database
db = client["testdb"]
collection = db["users"]

# insert sample data
collection.insert_one({"name": "Alice", "age": 25})

# read data
for doc in collection.find():
    print(doc)
