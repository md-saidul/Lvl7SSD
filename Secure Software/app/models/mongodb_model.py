from pymongo import MongoClient, ASCENDING, DESCENDING

def connect_mongo(uri, db_name):
    # If the URI is not provided, raise an error
    if not uri:
        raise ValueError("MongoDB URI is not provided.")

    client = MongoClient(uri, serverSelectionTimeoutMS=5000)  # 5 seconds timeout

    # Checks database connection
    client.admin.command('ping')

    database = client[db_name]

    create_indexes(database)

    return client, database


# The indexes help retrieving data efficiently
def create_indexes(database):
    # Support request indexes
    database.support_requests.create_index(
        [("case_id", ASCENDING)], 
        unique=True
    )

    database.support_requests.create_index(
        [
            ("student_id", ASCENDING),
            ("submission_date", DESCENDING)
        ]        
    )

    database.support_requests.create_index(
        [
            ("assigned_staff_id", ASCENDING),
            ("status", ASCENDING)
        ]
    )

    # Case update indexes
    database.case_updates.create_index(
        [
            ("case_id", ASCENDING),
            ("created_at", DESCENDING)
        ]
    )

    database.case_updates.create_index(
        [
            ("actor_user_id", ASCENDING),
            ("created_at", DESCENDING)
        ]
    )
