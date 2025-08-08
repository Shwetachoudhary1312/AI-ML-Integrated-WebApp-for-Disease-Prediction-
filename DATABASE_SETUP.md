# Disease Prediction System - Database Setup

## Overview
This system now uses a local SQLite database to store doctor information permanently, making the data persistent and visible on localhost. The system automatically falls back to SQLite if MySQL is not available.

## Database Setup

### Option 1: SQLite Database (Recommended - Already Setup)
✅ **COMPLETED** - Your SQLite database is already set up and working!

The system automatically uses SQLite database (`disease_prediction.db`) which has been created with:
- **20 doctors** across 4 specialities
- **General Medicine**: 5 doctors
- **Gastroenterologist**: 5 doctors  
- **Dermatologist**: 5 doctors
- **Cardiologist**: 5 doctors

### Option 2: MySQL Database (Optional)
If you want to use MySQL instead:
1. Install MySQL Server
2. Start MySQL service
3. Run `python setup_database.py`

## Files Added/Modified

### New Files:
- `setup_sqlite_database.py` - Creates SQLite database with doctor data
- `verify_database.py` - Verifies database contents
- `app_backup.py` - Backup of original app.py

### Modified Files:
- `app.py` - Updated to support both MySQL and SQLite databases

## Doctor Data in Database

### General Medicine Doctors (table1)
1. Dr. Rajesh Kumar - AIIMS Patna, Kurji
2. Dr. Priya Sharma - Patna Medical College Hospital  
3. Dr. Amit Singh - Mahavir Cancer Institute, Patna
4. Dr. Sunita Devi - Nalanda Medical College
5. Dr. Rakesh Gupta - Indira Gandhi Institute, Patna

### Gastroenterologist Doctors (table2)
1. Dr. Anil Mishra - Indira Gandhi Institute, Patna
2. Dr. Kavita Jha - PMCH Patna
3. Dr. Ravi Prakash - Asian Heart Institute, Patna
4. Dr. Santosh Kumar - Apollo Hospital, Patna
5. Dr. Pooja Singh - Max Healthcare, Patna

### Dermatologist Doctors (table3)
1. Dr. Meera Gupta - Skin Care Clinic, Boring Road
2. Dr. Suresh Yadav - Apollo Clinic Patna
3. Dr. Neha Verma - Max Healthcare, Patna
4. Dr. Rajesh Sinha - Derma Care Centre, Kankarbagh
5. Dr. Anjali Kumari - Patna Skin Clinic, Fraser Road

### Cardiologist Doctors (table4)
1. Dr. Vikash Kumar - Cardiac Care Centre, Patna
2. Dr. Shweta Singh - Heart Care Hospital, Kankarbagh
3. Dr. Manoj Thakur - Cardiology Institute, Patna
4. Dr. Anita Kumari - AIIMS Patna Cardiology
5. Dr. Deepak Sharma - Nalanda Heart Centre

## How to Run

1. **Start the application:**
   ```
   python app.py
   ```

2. **Open browser and go to:**
   ```
   http://127.0.0.1:5000
   ```

3. **Navigate to "Find My Doctor" tab**

4. **Select speciality from dropdown:**
   - General Medicine
   - Gastroenterologist
   - Dermatologist
   - Cardiologist

5. **View doctor details** including name, address, phone, and specialization

## Database Management

### To verify database contents:
```
python verify_database.py
```

### To recreate database:
```
python setup_sqlite_database.py
```

### To add more doctors:
Edit `setup_sqlite_database.py` and add new doctor entries, then run the script.

## Features

✅ **Permanent Storage**: Doctor data is now stored in database, not hardcoded
✅ **Automatic Fallback**: Works with SQLite if MySQL is unavailable  
✅ **Multi-Database Support**: Supports both MySQL and SQLite
✅ **Easy Setup**: One command setup for SQLite database
✅ **Data Verification**: Script to verify database contents
✅ **Error Handling**: Graceful handling of database connection issues

## Troubleshooting

### If doctors are not visible:
1. Check if `disease_prediction.db` file exists in project directory
2. Run `python verify_database.py` to check database contents
3. If database is missing, run `python setup_sqlite_database.py`

### If you get database errors:
1. Delete `disease_prediction.db` file
2. Run `python setup_sqlite_database.py` to recreate
3. Restart the application with `python app.py`

## Application Status
🟢 **Application is currently running at http://127.0.0.1:5000**
🟢 **SQLite database is connected and working**
🟢 **All 20 doctors are available in the database**
🟢 **Doctor data is permanent and persistent**
