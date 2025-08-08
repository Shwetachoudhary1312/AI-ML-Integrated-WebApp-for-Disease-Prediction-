import mysql.connector
from mysql.connector import Error

def setup_database():
    try:
        # Connect to MySQL server (without specifying database first)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''  # Change this if you set a password during MySQL installation
        )
        
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS disease_prediction")
        cursor.execute("USE disease_prediction")
        
        print("Database 'disease_prediction' created/selected successfully!")
        
        # Create table1 for General Medicine doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table1 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                address VARCHAR(200) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                speciality VARCHAR(100) NOT NULL,
                disease VARCHAR(200) NOT NULL
            )
        """)
        
        # Create table2 for Gastroenterologist doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table2 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                address VARCHAR(200) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                speciality VARCHAR(100) NOT NULL,
                disease VARCHAR(200) NOT NULL
            )
        """)
        
        # Create table3 for Dermatologist doctors
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table3 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                address VARCHAR(200) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                speciality VARCHAR(100) NOT NULL,
                disease VARCHAR(200) NOT NULL
            )
        """)
        
        # Create table4 for Cardiologist doctors (if needed)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS table4 (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                address VARCHAR(200) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                speciality VARCHAR(100) NOT NULL,
                disease VARCHAR(200) NOT NULL
            )
        """)
        
        # Create patient table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patient (
                sno INT AUTO_INCREMENT PRIMARY KEY,
                Gender VARCHAR(80) NOT NULL,
                Age VARCHAR(120) NOT NULL,
                Symptom1 VARCHAR(120),
                Symptom2 VARCHAR(120),
                Symptom3 VARCHAR(120),
                Symptom4 VARCHAR(120),
                Symptom5 VARCHAR(120),
                Symptom6 VARCHAR(120),
                Symptom7 VARCHAR(120),
                Disease VARCHAR(120)
            )
        """)
        
        print("All tables created successfully!")
        
        # Clear existing data
        cursor.execute("DELETE FROM table1")
        cursor.execute("DELETE FROM table2")
        cursor.execute("DELETE FROM table3")
        cursor.execute("DELETE FROM table4")
        
        # Insert General Medicine doctors into table1
        general_medicine_doctors = [
            ("Dr. Rajesh Kumar", "AIIMS Patna, Kurji", "0612-2451234", "General Medicine", "Fever, Cold, General Health"),
            ("Dr. Priya Sharma", "Patna Medical College Hospital", "0612-2678901", "General Medicine", "Diabetes, Hypertension"),
            ("Dr. Amit Singh", "Mahavir Cancer Institute, Patna", "0612-2234567", "General Medicine", "General Consultation"),
            ("Dr. Sunita Devi", "Nalanda Medical College", "0612-2345678", "General Medicine", "Common Infections")
        ]
        
        cursor.executemany("""
            INSERT INTO table1 (name, address, phone, speciality, disease)
            VALUES (%s, %s, %s, %s, %s)
        """, general_medicine_doctors)
        
        # Insert Gastroenterologist doctors into table2
        gastroenterologist_doctors = [
            ("Dr. Anil Mishra", "Indira Gandhi Institute, Patna", "0612-2456789", "Gastroenterologist", "Liver, Stomach, Digestive Issues"),
            ("Dr. Kavita Jha", "PMCH Patna", "0612-2567890", "Gastroenterologist", "Gastritis, Ulcers"),
            ("Dr. Ravi Prakash", "Asian Heart Institute, Patna", "0612-2678012", "Gastroenterologist", "IBS, Acid Reflux"),
            ("Dr. Santosh Kumar", "Apollo Hospital, Patna", "0612-2789134", "Gastroenterologist", "Hepatitis, Liver Diseases")
        ]
        
        cursor.executemany("""
            INSERT INTO table2 (name, address, phone, speciality, disease)
            VALUES (%s, %s, %s, %s, %s)
        """, gastroenterologist_doctors)
        
        # Insert Dermatologist doctors into table3
        dermatologist_doctors = [
            ("Dr. Meera Gupta", "Skin Care Clinic, Boring Road", "0612-2789123", "Dermatologist", "Skin Diseases, Acne"),
            ("Dr. Suresh Yadav", "Apollo Clinic Patna", "0612-2890234", "Dermatologist", "Eczema, Psoriasis"),
            ("Dr. Neha Verma", "Max Healthcare, Patna", "0612-2901345", "Dermatologist", "Skin Allergies"),
            ("Dr. Rajesh Sinha", "Derma Care Centre, Kankarbagh", "0612-3012457", "Dermatologist", "Hair Fall, Skin Infections")
        ]
        
        cursor.executemany("""
            INSERT INTO table3 (name, address, phone, speciality, disease)
            VALUES (%s, %s, %s, %s, %s)
        """, dermatologist_doctors)
        
        # Insert Cardiologist doctors into table4
        cardiologist_doctors = [
            ("Dr. Vikash Kumar", "Cardiac Care Centre, Patna", "0612-3012456", "Cardiologist", "Heart Disease, BP"),
            ("Dr. Shweta Singh", "Heart Care Hospital, Kankarbagh", "0612-3123567", "Cardiologist", "Chest Pain, Heart Attack"),
            ("Dr. Manoj Thakur", "Cardiology Institute, Patna", "0612-3234678", "Cardiologist", "Heart Rhythm Problems"),
            ("Dr. Anita Kumari", "AIIMS Patna Cardiology", "0612-3345789", "Cardiologist", "Bypass Surgery, Valve Diseases")
        ]
        
        cursor.executemany("""
            INSERT INTO table4 (name, address, phone, speciality, disease)
            VALUES (%s, %s, %s, %s, %s)
        """, cardiologist_doctors)
        
        # Commit the transaction
        connection.commit()
        
        print("All doctor data inserted successfully!")
        print(f"General Medicine doctors: {len(general_medicine_doctors)}")
        print(f"Gastroenterologist doctors: {len(gastroenterologist_doctors)}")
        print(f"Dermatologist doctors: {len(dermatologist_doctors)}")
        print(f"Cardiologist doctors: {len(cardiologist_doctors)}")
        
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        if 'connection' in locals():
            connection.rollback()
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    setup_database()
