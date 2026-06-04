from flask import Flask, render_template, request, redirect, session
import sqlite3
import joblib
import numpy as np

app = Flask(__name__)
app.secret_key = "secret123"

# Load ML Model
model = joblib.load('models/forest.pkl')

# Home
@app.route('/')
def home():

    if 'user' not in session:
        return redirect('/login')

    return render_template('index.html')

# Signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('signup.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cur.fetchone()

        conn.close()

        if user:

            session['user'] = username

            return redirect('/')

    return render_template('login.html')

# Logout
@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/login')

# Prediction
@app.route('/predict', methods=['POST'])
def predict():

    age = float(request.form['age'])
    weight = float(request.form['weight'])
    height = float(request.form['height'])
    heart_rate = float(request.form['heart_rate'])
    stress = float(request.form['stress'])
    sleep = float(request.form['sleep'])

    # BMI
    bmi = weight / ((height / 100) ** 2)

    # Prediction
    data = np.array([[age, weight, height,
                      heart_rate, stress, sleep]])

    prediction = model.predict(data)

    if prediction[0] == 0:

        result = "Low Blood Pressure"
        tips = "Drink more water and avoid stress."

    elif prediction[0] == 1:

        result = "Normal Blood Pressure"
        tips = "Maintain healthy lifestyle."

    else:

        result = "High Blood Pressure"
        tips = "Reduce salt and exercise."

    # BMI Category
    if bmi < 18.5:
        bmi_category = "Underweight"

    elif bmi < 25:
        bmi_category = "Normal"

    elif bmi < 30:
        bmi_category = "Overweight"

    else:
        bmi_category = "Obese"

    # Save History
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO history(username,prediction,bmi) VALUES(?,?,?)",
        (session['user'], result, bmi)
    )

    conn.commit()
    conn.close()

    return render_template(
        'result.html',
        prediction=result,
        bmi=round(bmi, 2),
        bmi_category=bmi_category,
        tips=tips
    )

# History
@app.route('/history')
def history():

    conn = sqlite3.connect('users.db')
    cur = conn.cursor()

    cur.execute(
        "SELECT prediction,bmi FROM history WHERE username=?",
        (session['user'],)
    )

    rows = cur.fetchall()

    conn.close()

    return render_template('history.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)