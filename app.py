import csv
from flask import Flask, render_template, request, redirect, url_for, session
import json
import sqlite3
import os
import diseaseprediction

# --- Database Setup ---
# This section attempts to connect to a database, preferring MySQL over SQLite.
# It also includes a fallback mechanism with hardcoded data if no database is available.

# Try to import the MySQL connector library
try:
    import mysql.connector
    MYSQL_AVAILABLE = True
except ImportError:
    MYSQL_AVAILABLE = False
    print("Warning: MySQL connector for Python is not installed. Will attempt to use SQLite.")

# Load configuration from config.json
with open('config.json', 'r') as c:
    params = json.load(c)["params"]

# Initialize Flask App
app = Flask(__name__)
app.secret_key = 'super-secret-key'

# Global variables for database connections
database = None
db_type = None  # Will be 'mysql' or 'sqlite'

# --- Database Connection Logic ---
# 1. Try to connect to MySQL
if MYSQL_AVAILABLE:
    try:
        database = mysql.connector.connect(
            host=params['mysql_host'],
            user=params['mysql_user'],
            password=params['mysql_password'],
            database=params['mysql_db']
        )
        db_type = 'mysql'
        print("Successfully connected to MySQL database.")
    except Exception as e:
        print(f"MySQL connection failed: {e}")
        database = None

# 2. If MySQL failed, try to connect to SQLite
if database is None:
    try:
        sqlite_db_path = params['sqlite_db_path']
        if os.path.exists(sqlite_db_path):
            database = sqlite3.connect(sqlite_db_path, check_same_thread=False)
            database.row_factory = sqlite3.Row # Allows accessing columns by name
            db_type = 'sqlite'
            print("Successfully connected to SQLite database.")
        else:
            print(f"Warning: SQLite database file not found at '{sqlite_db_path}'.")
    except Exception as e:
        print(f"SQLite connection failed: {e}")
        database = None

# 3. If all database connections fail
if database is None:
    print("CRITICAL: No database connection available. The app will run with limited functionality using fallback data.")

# --- Load Symptoms from CSV ---
# This list is used to populate the datalist in the symptom checker form.
try:
    with open('templates/Testing.csv', newline='') as f:
        reader = csv.reader(f)
        symptoms_list = next(reader)
        symptoms_list = symptoms_list[:len(symptoms_list) - 1]
except FileNotFoundError:
    print("Warning: 'templates/Testing.csv' not found. Symptom suggestions will be unavailable.")
    symptoms_list = []


# --- Helper Function for Fallback Data ---
def get_fallback_doctor_data():
    """Returns hardcoded doctor data when the database is unavailable."""
    return [
        {"name": "Dr. Rajesh Kumar", "address": "AIIMS Patna, Kurji", "phone": "0612-2451234", "specialty": "General Medicine", "treats": "Fever, Cold, General Health"},
        {"name": "Dr. Priya Sharma", "address": "Patna Medical College Hospital", "phone": "0612-2678901", "specialty": "General Medicine", "treats": "Diabetes, Hypertension"},
        {"name": "Dr. Anil Mishra", "address": "Indira Gandhi Institute, Patna", "phone": "0612-2456789", "specialty": "Gastroenterologist", "treats": "Liver, Stomach, Digestive Issues"},
        {"name": "Dr. Meera Gupta", "address": "Skin Care Clinic, Boring Road", "phone": "0612-2789123", "specialty": "Dermatologist", "treats": "Skin Diseases, Acne"},
        {"name": "Dr. Vikash Kumar", "address": "Cardiac Care Centre, Patna", "phone": "0612-3012456", "specialty": "Cardiologist", "treats": "Heart Disease, BP"},
        {"name": "Dr. Shweta Singh", "address": "Heart Care Hospital, Kankarbagh", "phone": "0612-3123567", "specialty": "Cardiologist", "treats": "Chest Pain, Heart Attack"},
    ]

# --- Main Application Routes ---

@app.route('/')
def home():
    """Renders the main home page (home.html)."""
    # List of specializations for the "Find Doctor" dropdown
    specializations = ["Cardiologist", "Dermatologist", "Gastroenterologist", "General Medicine"]
    return render_template('home.html', symptoms=symptoms_list, specializations=specializations)

@app.route('/doctors')
def doctor_list_page():
    """
    Renders the default page with the filterable list of all doctors.
    This is designed to work with the 'default.html' template.
    """
    all_doctors = []
    if database:
        try:
            cursor = database.cursor(dictionary=True if db_type == 'mysql' else False)
            # A single query to get all doctors from all tables
            query = """
            SELECT name, address, phone, speciality, disease AS treats FROM table1
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table2
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table3
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table4;
            """
            cursor.execute(query)
            all_doctors = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Database query failed in /doctors: {e}")
            all_doctors = get_fallback_doctor_data()
    else:
        all_doctors = get_fallback_doctor_data()
        
    # The new default.html expects a single list named 'doctors'
    return render_template('default.html', symptoms=symptoms_list, doctors=all_doctors)

@app.route('/disease_predict', methods=['POST'])
def disease_predict():
    """
    Handles the symptom form submission, predicts the disease,
    and renders the prediction result page.
    """
    selected_symptoms = []
    # Safely get all 7 symptoms from the form
    for i in range(1, 8):
        symptom = request.form.get(f'Symptom{i}')
        if symptom and (symptom not in selected_symptoms):
            selected_symptoms.append(symptom)
            
    # Call the prediction function
    disease = diseaseprediction.dosomething(selected_symptoms)
    
    # NOTE: Saving to the database is commented out as it requires a specific
    # database schema (patient table) which may not be set up.
    # You can uncomment this if your patient table is ready.
    """
    try:
        gender = request.form.get('gender')
        age = request.form.get('age')
        # ... get all symptoms again for saving ...
        if db_type == 'mysql':
            # SQLAlchemy save logic here
            pass
        elif db_type == 'sqlite':
            # SQLite save logic here
            pass
    except Exception as e:
        print(f"Error saving patient data: {e}")
    """
    
    # CORRECTED: Pass the 'disease' variable to the template
    return render_template('disease_predict.html', disease=disease)

@app.route('/find_doctor', methods=['POST'])
def find_doctor():
    """
    Handles the doctor search form, queries the database for the
    requested specialty, and renders the results page.
    """
    specialty_query = request.form.get('doctor', '').strip()
    found_doctors = []

    if not specialty_query:
        # If search is empty, maybe redirect home or show all doctors
        return redirect(url_for('doctor_list_page'))

    if database:
        try:
            cursor = database.cursor(dictionary=True if db_type == 'mysql' else False)
            # Use a parameterized query to prevent SQL injection
            query = """
            SELECT name, address, phone, speciality, disease AS treats FROM table1 WHERE speciality LIKE %s
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table2 WHERE speciality LIKE %s
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table3 WHERE speciality LIKE %s
            UNION ALL
            SELECT name, address, phone, speciality, disease AS treats FROM table4 WHERE speciality LIKE %s;
            """
            # For SQLite, the placeholder is '?' instead of '%s'
            if db_type == 'sqlite':
                query = query.replace('%s', '?')

            # The search term should be wrapped in '%' for a 'contains' search
            search_term = f"%{specialty_query}%"
            cursor.execute(query, (search_term, search_term, search_term, search_term))
            found_doctors = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Error finding doctor: {e}")
            # Fallback for search: filter the hardcoded list
            all_fallback_doctors = get_fallback_doctor_data()
            found_doctors = [doc for doc in all_fallback_doctors if specialty_query.lower() in doc['specialty'].lower()]
    else:
        # Fallback for search if no DB connection
        all_fallback_doctors = get_fallback_doctor_data()
        found_doctors = [doc for doc in all_fallback_doctors if specialty_query.lower() in doc['specialty'].lower()]
    
    # Render the new, beautiful results page
    return render_template('doctor_results.html', doctors=found_doctors, query=specialty_query)


# --- Admin and Authentication Routes ---

@app.route("/dashboard", methods=['GET', 'POST'])
def dashboard():
    """Handles admin login and displays the dashboard."""
    if 'user' in session and session['user'] == params['admin_user']:
        # Admin is already logged in
        # Fetch data for the dashboard (simplified)
        all_patient_data = []
        if db_type == 'sqlite':
             try:
                cursor = database.cursor()
                cursor.execute("SELECT * FROM patient")
                all_patient_data = cursor.fetchall()
             except Exception as e:
                 print(f"Could not fetch patient data for dashboard: {e}")
        # Add similar logic for MySQL if needed
        return render_template('dashboard.html', params=params, data=all_patient_data)

    if request.method == 'POST':
        # User is attempting to log in
        username = request.form.get('uname')
        userpass = request.form.get('pass')
        if username == params['admin_user'] and userpass == params['admin_pass']:
            # Login successful
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            # Login failed
            # You can add a flash message here for better UX
            return render_template('login.html', params=params, error="Invalid credentials")

    # If not logged in and not a POST request, show login page
    return render_template('login.html', params=params)

@app.route('/logout')
def logout():
    """Logs the admin out by clearing the session."""
    session.pop('user', None)
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
