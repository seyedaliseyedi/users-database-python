import psycopg2

# Connect to the database
conn = psycopg2.connect(
    dbname="trainingdb",
    user="traininguser",
    password="1234",
    host="192.168.44.128",
    port="5432"
)
cur = conn.cursor()
print("✅ Connection established.\n")

# Drop the table if it exists and create a new one
cur.execute("DROP TABLE IF EXISTS users;")
cur.execute("CREATE TABLE users (name TEXT UNIQUE, role TEXT, age INTEGER);")
conn.commit()
print("✅ 'users' table ready.\n")

# Data to insert
users_data = [
    ("Araz", "admin", 28),
    ("Anisa", "user", 22),
    ("Sahar", "manager", 31),
    ("Erfan", "user", 19),
    ("Micasa", "moderator", 25),
    ("Omid", "admin", 30),
    ("Amirhosein", "user", 21),
    ("Linux", "system", 50)
]

# Insert data into the table
cur.executemany("INSERT INTO users (name, role, age) VALUES (%s, %s, %s);", users_data)
conn.commit()
print("✅ Data inserted.\n")

# Fetch data from the table
cur.execute("SELECT name, role, age FROM users;")
rows = cur.fetchall()

# Process the data
name_list = [r[0] for r in rows]                 # List of names
name_set = set(name_list)                        # Set of unique names
name_role_dict = {r[0]: r[1] for r in rows}     # Dictionary: name -> role
first_user = rows[0] if rows else None          # First user

# Display results
print("List:", name_list)
print("Set:", name_set)
print("Dict:", name_role_dict)
print("First user:", first_user)

# Close the connection
cur.close()
conn.close()
print("🔚 Connection closed.")
