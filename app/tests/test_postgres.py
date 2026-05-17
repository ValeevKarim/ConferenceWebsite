import psycopg2

conn = psycopg2.connect(
    host="postgres",   # IMPORTANT: service name, not localhost
    database="conference",
    user="postgres",
    password="1234",
    port=5432
)

print("Connected to PostgreSQL")

cur = conn.cursor()
cur.execute("SELECT 1;")
print(cur.fetchone())

conn.close()
