import sqlite3
import os

def setup_sqlite_database():
    """Setup SQLite database as an alternative to MySQL"""
    try:
        # Create database file in the project directory
        db_path = 'disease_prediction.db'
        
        # Remove existing database file if it exists
        if os.path.exists(db_path):
            os.remove(db_path)
            print("Removed existing database file")
        
        # Connect to SQLite database (creates file if it doesn't exist)
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        
        print("SQLite database 'disease_prediction.db' created successfully!")
        
        # Create table1 for General Medicine doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table1 (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                phone TEXT NOT NULL,
                speciality TEXT NOT NULL,
                disease TEXT NOT NULL
            )
        """)
        
        # Create table2 for Gastroenterologist doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table2 (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                phone TEXT NOT NULL,
                speciality TEXT NOT NULL,
                disease TEXT NOT NULL
            )
        """)
        
        # Create table3 for Dermatologist doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table3 (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                phone TEXT NOT NULL,
                speciality TEXT NOT NULL,
                disease TEXT NOT NULL
            )
        """)
        
        # Create table4 for Cardiologist doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table4 (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                phone TEXT NOT NULL,
                speciality TEXT NOT NULL,
                disease TEXT NOT NULL
            )
        """)
        
        # Create patient table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patient (
                sno INTEGER PRIMARY KEY AUTOINCREMENT,
                Gender TEXT NOT NULL,
                Age TEXT NOT NULL,
                Symptom1 TEXT,
                Symptom2 TEXT,
                Symptom3 TEXT,
                Symptom4 TEXT,
                Symptom5 TEXT,
                Symptom6 TEXT,
                Symptom7 TEXT,
                Disease TEXT
            )
        """)
        
        print("All tables created successfully!")
        
        # Insert General Medicine doctors into table1
        general_medicine_doctors = [
            ("Dr. Rajesh Kumar", "AIIMS Patna, Kurji", "0612-2451234", "General Medicine", "Fever, Cold, General Health"),
            ("Dr. Priya Sharma", "Patna Medical College Hospital", "0612-2678901", "General Medicine", "Diabetes, Hypertension"),
            ("Dr. Amit Singh", "Mahavir Cancer Institute, Patna", "0612-2234567", "General Medicine", "General Consultation"),
            ("Dr. Sunita Devi", "Nalanda Medical College", "0612-2345678", "General Medicine", "Common Infections"),
            ("Dr. Rakesh Gupta", "Indira Gandhi Institute, Patna", "0612-2789012", "General Medicine", "Routine Checkups, Vaccinations")
        ]
        
        cursor.executemany("""
            INSERT INTO table1 (name, address, phone, speciality, disease)
            VALUES (?, ?, ?, ?, ?)
        """, general_medicine_doctors)
        
        # Insert Gastroenterologist doctors into table2
        gastroenterologist_doctors = [
            ("Dr. Anil Mishra", "Indira Gandhi Institute, Patna", "0612-2456789", "Gastroenterologist", "Liver, Stomach, Digestive Issues"),
            ("Dr. Kavita Jha", "PMCH Patna", "0612-2567890", "Gastroenterologist", "Gastritis, Ulcers"),
            ("Dr. Ravi Prakash", "Asian Heart Institute, Patna", "0612-2678012", "Gastroenterologist", "IBS, Acid Reflux"),
            ("Dr. Santosh Kumar", "Apollo Hospital, Patna", "0612-2789134", "Gastroenterologist", "Hepatitis, Liver Diseases"),
            ("Dr. Pooja Singh", "Max Healthcare, Patna", "0612-2890145", "Gastroenterologist", "Digestive Disorders, Endoscopy")
        ]
        
        cursor.executemany("""
            INSERT INTO table2 (name, address, phone, speciality, disease)
            VALUES (?, ?, ?, ?, ?)
        """, gastroenterologist_doctors)
        
        # Insert Dermatologist doctors into table3
        dermatologist_doctors = [
            ("Dr. Meera Gupta", "Skin Care Clinic, Boring Road", "0612-2789123", "Dermatologist", "Skin Diseases, Acne"),
            ("Dr. Suresh Yadav", "Apollo Clinic Patna", "0612-2890234", "Dermatologist", "Eczema, Psoriasis"),
            ("Dr. Neha Verma", "Max Healthcare, Patna", "0612-2901345", "Dermatologist", "Skin Allergies"),
            ("Dr. Rajesh Sinha", "Derma Care Centre, Kankarbagh", "0612-3012457", "Dermatologist", "Hair Fall, Skin Infections"),
            ("Dr. Anjali Kumari", "Patna Skin Clinic, Fraser Road", "0612-3123468", "Dermatologist", "Cosmetic Dermatology, Anti-aging")
        ]
        
        cursor.executemany("""
            INSERT INTO table3 (name, address, phone, speciality, disease)
            VALUES (?, ?, ?, ?, ?)
        """, dermatologist_doctors)
        
        # Insert Cardiologist doctors into table4
        cardiologist_doctors = [
            ("Dr. Vikash Kumar", "Cardiac Care Centre, Patna", "0612-3012456", "Cardiologist", "Heart Disease, BP"),
            ("Dr. Shweta Singh", "Heart Care Hospital, Kankarbagh", "0612-3123567", "Cardiologist", "Chest Pain, Heart Attack"),
            ("Dr. Manoj Thakur", "Cardiology Institute, Patna", "0612-3234678", "Cardiologist", "Heart Rhythm Problems"),
            ("Dr. Anita Kumari", "AIIMS Patna Cardiology", "0612-3345789", "Cardiologist", "Bypass Surgery, Valve Diseases"),
            ("Dr. Deepak Sharma", "Nalanda Heart Centre", "0612-3456890", "Cardiologist", "Angioplasty, Heart Failure")
        ]
        
        cursor.executemany("""
            INSERT INTO table4 (name, address, phone, speciality, disease)
            VALUES (?, ?, ?, ?, ?)
        """, cardiologist_doctors)
        
        # Commit the transaction
        connection.commit()
        
        print("All doctor data inserted successfully!")
        print(f"General Medicine doctors: {len(general_medicine_doctors)}")
        print(f"Gastroenterologist doctors: {len(gastroenterologist_doctors)}")
        print(f"Dermatologist doctors: {len(dermatologist_doctors)}")
        print(f"Cardiologist doctors: {len(cardiologist_doctors)}")
        
        # Verify data insertion
        for i, table_name in enumerate(['table1', 'table2', 'table3', 'table4'], 1):
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            print(f"Table {i} ({table_name}) has {count} records")
        
    except Exception as e:
        print(f"Error while setting up SQLite database: {e}")
        if 'connection' in locals():
            connection.rollback()
    finally:
        if 'connection' in locals():
            cursor.close()
            connection.close()
            print("SQLite connection closed.")

if __name__ == "__main__":
    setup_sqlite_database()
