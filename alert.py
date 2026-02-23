import mysql.connector
from twilio.rest import Client

# Twilio credentials
account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"
twilio_number = "+1507xxxxxxx"
your_number = "+91XXXXXXXXXX"

client = Client(account_sid, auth_token)

# DB connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_DB_PASSWORD",
    database="healthcare"
)

cursor = conn.cursor()

# Fetch pending alerts
cursor.execute("""
SELECT alert_id, patient_id, message
FROM alert_table
WHERE status='pending'
""")

alerts = cursor.fetchall()

# Send SMS
for alert in alerts:
    alert_id, patient_id, msg = alert

    message = client.messages.create(
        body=f"Patient {patient_id}: {msg}",
        from_=twilio_number,
        to=your_number
    )

    print("SMS sent:", message.sid)

    cursor.execute(
        "UPDATE alert_table SET status='sent' WHERE alert_id=%s",
        (alert_id,)
    )
    conn.commit()

cursor.close()
conn.close()