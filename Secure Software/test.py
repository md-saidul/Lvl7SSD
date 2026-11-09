from pymongo import MongoClient

# Conncect to MongoDB Server
client = MongoClient('mongodb+srv://mdsaiduli1102_db_user:Be482oYYiWxnVgg3@cluster0.cc77a98.mongodb.net/')
# Get the server information
server_info = client.server_info()

# Extract and print the MongoDB version
mongo_version = server_info['version']
print(f"MongoDB Version: {mongo_version}")
