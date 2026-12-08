from app import create_app
from app.extensions import db
from app.models.sqlite_model import User, Role, AuditLog
from app.models.mongodb_model import connect_mongo

app = create_app()

def initialise_sqlite():
    with app.app_context():
        # Create databse tables if they don't exist
        db.create_all()

        # Create default roles
        default_roles = ['admin', 'staff', 'student']

        for role_name in default_roles:
            existing_role = Role.query.filter_by(name=role_name).first()

            if not existing_role:
                new_role = Role(name=role_name)
                db.session.add(new_role)

        db.session.commit()

        print("SQLite database created successfully")

        print("Default roles created")
        for role in Role.query.order_by(Role.id).all():
            print("-", role.name)


def initialise_mongodb():
    client = None

    try:
        mongo_uri = app.config.get("MONGODB_URI")
        database_name = app.config.get("MONGODB_DATABASE")

        if not mongo_uri:
            raise ValueError(
                "MONGODB_URI is missing. "
                "Check your .env configuration."
            )

        if not database_name:
            raise ValueError(
                "MONGODB_DATABASE is missing."
            )

        client, database = connect_mongo(
            app.config["MONGODB_URI"],
            app.config["MONGODB_DATABASE"]
        )

        print("\nMongoDB connected successfully!")
        print("Database: ", database.name)
        print("Collections: ", database.list_collection_names())

    finally:
        if client:
            client.close()


if __name__ == "__main__":
    initialise_sqlite()
    initialise_mongodb()

    print("\nDatabases have been initialised!")