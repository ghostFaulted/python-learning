db_config = ("localhost", 5432, "grywalizacja_db")
print(f"Type: {type(db_config)}")
print(f"Host: {db_config[0]}")
print(f"Database: {db_config[-1]}")