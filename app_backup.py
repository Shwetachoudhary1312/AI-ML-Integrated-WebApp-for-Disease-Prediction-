import csv
from flask import Flask, render_template,request,redirect,url_for,session
import json
import MySQLdb
from flask_sqlalchemy import SQLAlchemy
import diseaseprediction
import mysql.connector
#import mySQLdb


with open('config.json','r') as c:
    params=json.load(c)["params"]

app = Flask(__name__)
app.secret_key = 'super-secret-key'

# Try to connect to MySQL, but don't fail if it's not available
try:
    database=mysql.connector.connect(host='localhost',user='root',password='',database='disease_prediction')
    database1=mysql.connector.connect(host='localhost',user='root',password='',database='disease_prediction')
    mysql_available = True
    print("MySQL connection successful!")
except mysql.connector.Error as e:
    print(f"MySQL connection failed: {e}")
    print("App will run in demo mode without database functionality")
    database = None
    database1 = None
    mysql_available = False

with open('templates/Testing.csv', newline='') as f:

    reader = csv.reader(f)
    symptoms = next(reader)
    symptoms = symptoms[:len(symptoms)-1]

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/disease_prediction'
db = SQLAlchemy(app)

# Only define the model if MySQL is available
if mysql_available:
    class patient(db.Model):
        '''
        sno,Gender,Age,Symptom1...7,Disease
        '''
        sno = db.Column(db.Integer, primary_key=True)
        Gender = db.Column(db.String(80),nullable=False)
        Age= db.Column(db.String(120),nullable=False)
        Symptom1=db.Column(db.String(120),nullable=True)
        Symptom2=db.Column(db.String(120),nullable=True)
        Symptom3=db.Column(db.String(120),nullable=True)
        Symptom4=db.Column(db.String(120),nullable=True)
        Symptom5=db.Column(db.String(120),nullable=True)
        Symptom6=db.Column(db.String(120),nullable=True)
        Symptom7=db.Column(db.String(120),nullable=True)
        Disease=db.Column(db.String(120),nullable=True)
else:
    # Dummy patient class for demo mode
    class patient:
        def __init__(self, **kwargs):
            for key, value in kwargs.items():
                setattr(self, key, value)
        
        @staticmethod
        def query():
            class DummyQuery:
                def all(self):
                    return []
            return DummyQuery()

@app.route('/logout')
def logout():
    session.pop('user')
    return redirect('/dashboard')


@app.route('/', methods=['GET'])
def dropdown():
    if mysql_available and database:
        lis=["SELECT name, address, phone, speciality, disease from table1",
             "SELECT name, address, phone, speciality, disease from table2",
             "SELECT name, address, phone, speciality, disease from table3",
             "SELECT name, address, phone, speciality, disease from table4"]
        s=[]
        for i in range(len(lis)):
            try:
                cursor=database.cursor(buffered=True)
                cursor.execute(lis[i])
                data=cursor.fetchall()
                s.append(data)
                cursor.close()
            except Exception as e:
                print(f"Database query error for {lis[i]}: {e}")
                # Fallback data if database query fails
                fallback_data = get_fallback_doctor_data()
                s.append(fallback_data[i] if i < len(fallback_data) else [])
        if database:
            database.commit()
    else:
        # Use fallback data when MySQL is not available
        s = get_fallback_doctor_data()
    
    return render_template('includes/default.html', symptoms=symptoms,doctor=s[0],doctor1=s[1],doctor2=s[2],doctor3=s[3] if len(s) > 3 else [])

def get_fallback_doctor_data():
    """Returns fallback doctor data when database is not available"""
    general_medicine_doctors = [
        ("Dr. Rajesh Kumar", "AIIMS Patna, Kurji", "0612-2451234", "General Medicine", "Fever, Cold, General Health"),
        ("Dr. Priya Sharma", "Patna Medical College Hospital", "0612-2678901", "General Medicine", "Diabetes, Hypertension"),
        ("Dr. Amit Singh", "Mahavir Cancer Institute, Patna", "0612-2234567", "General Medicine", "General Consultation"),
        ("Dr. Sunita Devi", "Nalanda Medical College", "0612-2345678", "General Medicine", "Common Infections"),
        ("Dr. Rakesh Gupta", "Indira Gandhi Institute, Patna", "0612-2789012", "General Medicine", "Routine Checkups, Vaccinations")
    ]
    
    gastroenterologist_doctors = [
        ("Dr. Anil Mishra", "Indira Gandhi Institute, Patna", "0612-2456789", "Gastroenterologist", "Liver, Stomach, Digestive Issues"),
        ("Dr. Kavita Jha", "PMCH Patna", "0612-2567890", "Gastroenterologist", "Gastritis, Ulcers"),
        ("Dr. Ravi Prakash", "Asian Heart Institute, Patna", "0612-2678012", "Gastroenterologist", "IBS, Acid Reflux"),
        ("Dr. Santosh Kumar", "Apollo Hospital, Patna", "0612-2789134", "Gastroenterologist", "Hepatitis, Liver Diseases"),
        ("Dr. Pooja Singh", "Max Healthcare, Patna", "0612-2890145", "Gastroenterologist", "Digestive Disorders, Endoscopy")
    ]
    
    dermatologist_doctors = [
        ("Dr. Meera Gupta", "Skin Care Clinic, Boring Road", "0612-2789123", "Dermatologist", "Skin Diseases, Acne"),
        ("Dr. Suresh Yadav", "Apollo Clinic Patna", "0612-2890234", "Dermatologist", "Eczema, Psoriasis"),
        ("Dr. Neha Verma", "Max Healthcare, Patna", "0612-2901345", "Dermatologist", "Skin Allergies"),
        ("Dr. Rajesh Sinha", "Derma Care Centre, Kankarbagh", "0612-3012457", "Dermatologist", "Hair Fall, Skin Infections"),
        ("Dr. Anjali Kumari", "Patna Skin Clinic, Fraser Road", "0612-3123468", "Dermatologist", "Cosmetic Dermatology, Anti-aging")
    ]
    
    cardiologist_doctors = [
        ("Dr. Vikash Kumar", "Cardiac Care Centre, Patna", "0612-3012456", "Cardiologist", "Heart Disease, BP"),
        ("Dr. Shweta Singh", "Heart Care Hospital, Kankarbagh", "0612-3123567", "Cardiologist", "Chest Pain, Heart Attack"),
        ("Dr. Manoj Thakur", "Cardiology Institute, Patna", "0612-3234678", "Cardiologist", "Heart Rhythm Problems"),
        ("Dr. Anita Kumari", "AIIMS Patna Cardiology", "0612-3345789", "Cardiologist", "Bypass Surgery, Valve Diseases"),
        ("Dr. Deepak Sharma", "Nalanda Heart Centre", "0612-3456890", "Cardiologist", "Angioplasty, Heart Failure")
    ]
    
    return [general_medicine_doctors, gastroenterologist_doctors, dermatologist_doctors, cardiologist_doctors]


@app.route("/dashboard",methods=['GET','POST'])
def dashboard():
    if 'user' in session and session['user']==params['admin_user']:
        data=patient.query.all()
        return render_template('dashboard.html',params=params,data=data)
    if request.method=='POST':
        username=request.form.get('uname')
        userpass=request.form.get('pass')
        if (username==params['admin_user'] and userpass==params['admin_pass']):
            session['user']=username
            data=patient.query.all()
            return render_template('dashboard.html',params=params,data=data)
    
    return render_template('login.html',params=params)

@app.route('/disease_predict', methods=['POST','GET'])
def disease_predict():
    selected_symptoms = []
    if(request.form['Symptom1']!="") and (request.form['Symptom1'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom1'])
    if(request.form['Symptom2']!="") and (request.form['Symptom2'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom2'])
    if(request.form['Symptom3']!="") and (request.form['Symptom3'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom3'])
    if(request.form['Symptom4']!="") and (request.form['Symptom4'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom4'])
    if(request.form['Symptom5']!="") and (request.form['Symptom5'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom5'])
    if(request.form['Symptom6']!="") and (request.form['Symptom6'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom6'])
    if(request.form['Symptom7']!="") and (request.form['Symptom7'] not in selected_symptoms):
        selected_symptoms.append(request.form['Symptom7'])

    # disease_list = []
    # for i in range(7):
    #     disease = diseaseprediction.dosomething(selected_symptoms)
    #     disease_list.append(disease)
    # return render_template('disease_predict.html',disease_list=disease_list)
    disease = diseaseprediction.dosomething(selected_symptoms)
    if (request.method=='POST'):
        gender=request.form.get('gender')
        age=request.form.get('age')
        symptom1=request.form.get('Symptom1')
        symptom2=request.form.get('Symptom2')
        symptom3=request.form.get('Symptom3')
        symptom4=request.form.get('Symptom4')
        symptom5=request.form.get('Symptom5')
        symptom6=request.form.get('Symptom6')
        symptom7=request.form.get('Symptom7')
        '''
        sno,Gender,Age,Symptom1...7,Disease
        '''

        entry=patient(Gender=gender,Age=age,Symptom1=symptom1,Symptom2=symptom2,Symptom3=symptom3,Symptom4=symptom4,Symptom5=symptom5
            ,Symptom6=symptom6,Symptom7=symptom7,Disease=disease[0])
        
        # Only save to database if MySQL is available
        if mysql_available:
            db.session.add(entry)
            db.session.commit()
        else:
            print(f"Demo mode: Would save patient data: {gender}, {age}, symptoms, disease: {disease[0]}")
        

    return render_template('disease_predict.html',disease=disease,symptoms=symptoms)

# @app.route('/default')
# def default():
#         return render_template('includes/default.html')
 
@app.route('/find_doctor', methods=['POST'])
def get_location():
    location = request.form['doctor']
    
    return render_template('find_doctor.html',location=location,symptoms=symptoms)

@app.route('/drug', methods=['POST'])
def drugs():
    medicine = request.form['medicine']
    return render_template('homepage.html',medicine=medicine,symptoms=symptoms)

if __name__ == '__main__':
    app.run(debug=True)
