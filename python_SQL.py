import sqlite3

# الاتصال بقاعدة البيانات
con = sqlite3.connect("clinic.db")
cursor = con.cursor()

# ------- إنشاء جداول المرضى -------
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    phone TEXT,
    address TEXT,
    history TEXT 
)
""")

# ------ إنشاء جداول الأطباء -------
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialty TEXT,
    phone TEXT
)
""")

# ------- إدارة المواعيد -------
cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    date TEXT,
    status TEXT,
    FOREIGN KEY(patient_id) REFERENCES patients(id),
    FOREIGN KEY(doctor_id) REFERENCES doctors(id)
)
""")

# ------- إدارة الأدوية --------
cursor.execute("""
CREATE TABLE IF NOT EXISTS pharmacy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    drug_name TEXT,
    quantity INTEGER,
    expiry_date TEXT
)
""")

# ------------------- إضافة مريض -----------------
def add_patient():
    name = input("Input the patient name 🫰: ")
    age = input("Input the patient age 🫰: ")
    phone = input("Input the patient phone 🫰: ")
    address = input("Input the patient address 🫰: ")
    history = input("Input the patient history 🫰: ")

    cursor.execute(
        "INSERT INTO patients(name, age, phone, address, history) VALUES (?, ?, ?, ?, ?)",
        (name, age, phone, address, history)
    )
    con.commit()
    print("✅ Patient added successfully ✅")

# ---------------- عرض المرضى -----------------
def show_patient():
    cursor.execute("SELECT * FROM patients")
    for row in cursor.fetchall():
        print(row)

# --------------- إضافة طبيب ---------------
def add_doctor():
    name = input("Input the doctor name 😊: ")
    specialty = input("Input the doctor specialty 😊: ")
    phone = input("Input the doctor phone 😊: ")

    cursor.execute(
        "INSERT INTO doctors(name, specialty, phone) VALUES (?, ?, ?)",
        (name, specialty, phone)
    )
    con.commit()
    print("✅ Doctor added successfully ✅")

# ---------------- عرض الأطباء ------------------
def show_doctor():
    cursor.execute("SELECT * FROM doctors")
    for row in cursor.fetchall():
        print(row)
#-----------------حجز المواعيد--------------------
def add_appointment():
    patient_id = int(input(" number patinet: "))
    doctor_id = int(input("number doctor: "))
    date = input("date (YYYY-MM-DD): ")
    cursor.execute("INSERT INTO appointments (patient_id, doctor_id, date, status) VALUES (?, ?, ?, ?)",
                   (patient_id, doctor_id, date,"Available"))
    con.commit()
    print("✅ the Done appointments ✅")
#--------------عرض المواعيد-----------------------    
def show_appointment():
    cursor.execute("SELECT * FROM appointments ")
    for row in cursor.fetchall():
        print(row)
#------------اضافة الدواء---------------------------
def add_drug():
    name = input("اسم الدواء: ")
    quantity = int(input("الكمية: "))
    expiry = input("تاريخ الانتهاء: ")
    cursor.execute("INSERT INTO pharmacy (drug_name, quantity, expiry_date) VALUES (?, ?, ?)",
                   (name, quantity, expiry))
    con.commit()
    print("✅the add drug Done✅")

#----------------عرض الدواء--------------------
def show_drugs():
    cursor.execute("SELECT * FROM pharmacy")
    for row in cursor.fetchall():
        print(row)

#---------------التقرير الشامل-------------------
def report():
    print("\n-------------📊 Clinic Report:---------------")
    
    cursor.execute("SELECT COUNT(*) FROM patients")
    print("Total Patients:", cursor.fetchone()[0])
 
    cursor.execute("SELECT COUNT(*) FROM doctors")
    print("Total Doctors:", cursor.fetchone()[0])
 
    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status='available'")
    print("Available Appointments:", cursor.fetchone()[0])

    cursor.execute("SELECT drug_name FROM pharmacy WHERE quantity <= 0")
    drugs = cursor.fetchall()
    if drugs:
        print("\n❌ Out of Stock Drugs:")
        for drug in drugs:
            print("-", drug[0])
    else:
        print("\n✅ All drugs are in stock")

# ---------------- القائمة الرئيسية ----------------
def menu():
    while True:
        print("\n====== Clinic Management System ======")
        print("1. Add patient")
        print("2. Show patients")
        print("3. Add doctor")
        print("4. Show doctors")
        print("5. Add appointment")
        print("6. Show appointment")
        print("7. Add drugs")
        print("8. Show drugs")
        print("9. report")
        print("0. Exit")

        choice = input("Choice number 🎲: ")

        if choice == "1":
            add_patient()
            
        elif choice == "2":
            show_patient()
            
        elif choice == "3":
            add_doctor()
            
        elif choice == "4":
            show_doctor()
            
        elif choice == "5":
            add_appointment()
            
        elif choice == "6":
            show_appointment()
            
        elif choice=="7":
            add_drug()
        
        elif choice=="8":
            show_drugs()    

        elif choice=="9":
            report()
                  
        elif choice == "0":
            print("Exiting system... 🩺")
            break
        else:
            print("Invalid choice, try again!")

# تشغيل القائمة
menu()

con.commit()
con.close()
