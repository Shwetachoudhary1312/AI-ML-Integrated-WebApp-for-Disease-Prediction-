import sqlite3

def verify_database():
    """Verify the data in the SQLite database"""
    try:
        conn = sqlite3.connect('disease_prediction.db')
        cursor = conn.cursor()
        
        tables = ['table1', 'table2', 'table3', 'table4']
        specialities = ['General Medicine', 'Gastroenterologist', 'Dermatologist', 'Cardiologist']
        
        for i, (table, speciality) in enumerate(zip(tables, specialities)):
            print(f"\n=== {speciality} Doctors ({table}) ===")
            cursor.execute(f"SELECT name, address, phone, speciality, disease FROM {table}")
            doctors = cursor.fetchall()
            
            for j, doctor in enumerate(doctors, 1):
                name, address, phone, spec, disease = doctor
                print(f"{j}. Dr. {name}")
                print(f"   Address: {address}")
                print(f"   Phone: {phone}")
                print(f"   Speciality: {spec}")
                print(f"   Treats: {disease}")
                print()
        
        conn.close()
        print("Database verification completed successfully!")
        
    except Exception as e:
        print(f"Error verifying database: {e}")

if __name__ == "__main__":
    verify_database()
