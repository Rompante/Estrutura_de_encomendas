@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
cursor = dbapi_connection.cursor() cursor.execute("PRAGMA foreign_keys=ON")
cursor.close()