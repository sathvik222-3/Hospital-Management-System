import mysql.connector
from datetime import date

# -------- DATABASE CONNECTION --------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",  # Replace with your password
    database="hospital_db"
)

cursor = conn.cursor()

# -------- LOGIN SYSTEM --------
def login():
    print("===== HOSPITAL MANAGEMENT SYSTEM LOGIN =====")
    username = input("Username: ")
    password = input("Password: ")

    cursor.execute(
        "SELECT * FROM login WHERE username=%s AND password=%s",
        (username, password)
    )

    if cursor.fetchone():
        print("Login Successful!\n")
        return True
    else:
        print("Invalid Credentials!\n")
        return False

# -------- PATIENT FUNCTIONS --------
def add_patient():
    name = input("Name: ")
    age = int(input("Age: "))
    gender = input("Gender: ")
    phone = input("Phone: ")

    cursor.execute(
        "INSERT INTO patients (name, age, gender, phone) VALUES (%s,%s,%s,%s)",
        (name, age, gender, phone)
    )
    conn.commit()
    print("Patient Added Successfully!\n")

def search_patient():
    pid = int(input("Enter Patient ID: "))
    cursor.execute("SELECT * FROM patients WHERE patient_id=%s", (pid,))
    patient = cursor.fetchone()

    if patient:
        print("\nPatient Details:")
        print("ID:", patient[0])
        print("Name:", patient[1])
        print("Age:", patient[2])
        print("Gender:", patient[3])
        print("Phone:", patient[4], "\n")
    else:
        print("Patient Not Found!\n")

def delete_patient():
    pid = int(input("Enter Patient ID: "))
    cursor.execute("DELETE FROM patients WHERE patient_id=%s", (pid,))
    conn.commit()
    print("Patient Deleted Successfully!\n")

# -------- DOCTOR FUNCTIONS --------
def add_doctor():
    name = input("Doctor Name: ")
    specialization = input("Specialization: ")

    cursor.execute(
        "INSERT INTO doctors (name, specialization) VALUES (%s,%s)",
        (name, specialization)
    )
    conn.commit()
    print("Doctor Added Successfully!\n")

def view_doctors():
    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    print("\nDoctor List:")
    for doc in doctors:
        print("ID:", doc[0], "| Name:", doc[1], "| Specialization:", doc[2])
    print()

# -------- APPOINTMENT FUNCTIONS --------
def book_appointment():
    pid = int(input("Patient ID: "))
    did = int(input("Doctor ID: "))

    cursor.execute(
        "INSERT INTO appointments (patient_id, doctor_id, appointment_date) VALUES (%s,%s,%s)",
        (pid, did, date.today())
    )
    conn.commit()
    print("Appointment Booked Successfully!\n")

def view_appointments():
    cursor.execute("""
        SELECT patients.name, doctors.name, appointment_date
        FROM appointments
        INNER JOIN patients ON appointments.patient_id = patients.patient_id
        INNER JOIN doctors ON appointments.doctor_id = doctors.doctor_id
    """)
    records = cursor.fetchall()

    print("\nAppointments:")
    for row in records:
        print("Patient:", row[0], "| Doctor:", row[1], "| Date:", row[2])
    print()

# -------- MAIN MENU --------
def menu():
    while True:
        print("===== HOSPITAL MANAGEMENT SYSTEM =====")
        print("1. Add Patient")
        print("2. Search Patient")
        print("3. Delete Patient")
        print("4. Add Doctor")
        print("5. View Doctors")
        print("6. Book Appointment")
        print("7. View Appointments")
        print("8. Exit")

        choice = input("Enter Choice: ")

        if choice == '1':
            add_patient()
        elif choice == '2':
            search_patient()
        elif choice == '3':
            delete_patient()
        elif choice == '4':
            add_doctor()
        elif choice == '5':
            view_doctors()
        elif choice == '6':
            book_appointment()
        elif choice == '7':
            view_appointments()
        elif choice == '8':
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice!\n")

# -------- PROGRAM START --------
if login():
    menu()

cursor.close()
conn.close()