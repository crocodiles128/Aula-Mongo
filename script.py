import json
import time
import psycopg2
from psycopg2.extras import Json
import pymongo

# Generate nested JSON with 15 levels
def generate_nested_json(depth=15):
    if depth == 0:
        return "final_value"
    return {"level" + str(depth): generate_nested_json(depth - 1)}

nested_json = generate_nested_json()

# Postgres connection
def connect_postgres():
    return psycopg2.connect(
        dbname="testdb",
        user="user",
        password="password",
        host="localhost",
        port="5432"
    )

# Mongo connection
def connect_mongo():
    client = pymongo.MongoClient("mongodb://admin:password@localhost:27017/")
    return client["testdb"]["testcollection"]

# Insert into Postgres
def insert_postgres(data):
    conn = connect_postgres()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS json_table (id SERIAL PRIMARY KEY, data JSONB);")
    cur.execute("INSERT INTO json_table (data) VALUES (%s) RETURNING id;", (Json(data),))
    inserted_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return inserted_id

# Query Postgres 15th level
def query_postgres_15th_level(inserted_id):
    conn = connect_postgres()
    cur = conn.cursor()
    path_array = [f"level{i}" for i in range(15, 0, -1)]
    cur.execute("SELECT data #> %s FROM json_table WHERE id = %s;", (path_array, inserted_id))
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return result

# Insert into Mongo
def insert_mongo(data):
    collection = connect_mongo()
    result = collection.insert_one(data)
    return result.inserted_id

# Query Mongo 15th level
def query_mongo_15th_level():
    collection = connect_mongo()
    doc = collection.find_one({}, {'_id': 0})
    current = doc
    for i in range(15, 0, -1):
        current = current[f'level{i}']
    return current

# Main execution
if __name__ == "__main__":
    print("Generated nested JSON:")
    print(json.dumps(nested_json, indent=2))

    # Postgres insert
    start_time = time.time()
    pg_id = insert_postgres(nested_json)
    pg_insert_time = time.time() - start_time
    print(f"Postgres insert time: {pg_insert_time:.4f} seconds")

    # Postgres query
    start_time = time.time()
    pg_result = query_postgres_15th_level(pg_id)
    pg_query_time = time.time() - start_time
    print(f"Postgres query result: {pg_result}")
    print(f"Postgres query time: {pg_query_time:.4f} seconds")

    # Mongo insert
    start_time = time.time()
    mongo_id = insert_mongo(nested_json)
    mongo_insert_time = time.time() - start_time
    print(f"Mongo insert time: {mongo_insert_time:.4f} seconds")

    # Mongo query
    start_time = time.time()
    mongo_result = query_mongo_15th_level()
    mongo_query_time = time.time() - start_time
    print(f"Mongo query result: {mongo_result}")
    print(f"Mongo query time: {mongo_query_time:.4f} seconds")

    # Report
    print("\nComparative Report:")
    print(f"Insert Time - Postgres: {pg_insert_time:.4f}s, Mongo: {mongo_insert_time:.4f}s")
    print(f"Query Time - Postgres: {pg_query_time:.4f}s, Mongo: {mongo_query_time:.4f}s")
    print("Effort: Both are straightforward with libraries, but Postgres JSONB requires path syntax, Mongo uses dot notation. Difficulty similar for deep nesting.")