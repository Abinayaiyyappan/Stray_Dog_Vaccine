import mysql.connector
from datetime import datetime

# Example: Dog ID from step3_identification.py
detected_dog_id = "D001"  # replace with actual Dog ID from Step 3 output

# Connect to MySQL
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Bala@2004",
        database="stray_dogs_db"  # your database name
    )
    cursor = db.cursor(dictionary=True)
    print("✅ Database Connected Successfully")
except Exception as e:
    print("❌ Database Connection Failed:", e)
    exit()

# Query vaccination record
cursor.execute("SELECT dog_name, last_vaccination_date, next_due_date FROM dogs WHERE dog_id = %s", (detected_dog_id,))
record = cursor.fetchone()

if record:
    dog_name = record['dog_name']
    last_vacc = record['last_vaccination_date']
    next_due = record['next_due_date']
    
    today = datetime.today().date()
    if next_due >= today:
        status = "Vaccinated ✅"
        action = "-"
    else:
        status = "Not Vaccinated ❌"
        action = "Add to vaccination list"
    
    print(f"Dog ID: {detected_dog_id}")
    print(f"Dog Name: {dog_name}")
    print(f"Last Vaccination: {last_vacc}")
    print(f"Next Due: {next_due}")
    print(f"Vaccination Status: {status}")
    print(f"Action: {action}")

else:
    print(f"Dog ID: {detected_dog_id} not found in database.")
    print("Action: Register new stray dog")

# Close connection
cursor.close()
db.close()
