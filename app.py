from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # XAMPP default is empty
    database="crud"
)
cursor = db.cursor()

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/', methods=['GET' , 'POST'])
def submit():
    message=''
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    sql = "INSERT INTO user (name, email, phone) VALUES (%s, %s, %s)"
    values = (name, email, phone)
    cursor.execute(sql, values)
    db.commit()
    message="Data inserted successfully"
    return render_template('form.html', message=message)

@app.route('/home')
def home_page():
    cursor.execute("SELECT * FROM user")
    users=cursor.fetchall()
    return render_template('home.html',users=users)

@app.route('/delete/<int:user_id>')
def delete_user(user_id):
    cursor.execute("DELETE FROM user WHERE id=%s",(user_id,))
    db.commit()
    return redirect('/home')

@app.route('/edit/<int:user_id>' ,methods=['GET'])
def edit_user(user_id):
    message1=''
    cursor.execute("SELECT * FROM user WHERE id=%s",(user_id,))
    user=cursor.fetchone()
    return render_template('edit.html', user=user)
# @app.route('/update/<int:user_id>', methods=['GET' , 'POST'])
# def update(user_id):
#     name = request.form['name']
#     email = request.form['email']
#     phone = request.form['phone']
#     sql = "UPDATE user SET name=%s, email=%s, phone=%s WHERE id=%s"
#     values = (name, email, phone, user_id)
#     cursor.execute(sql, values)
#     db.commit()
#     cursor.execute("SELECT * FROM user WHERE id=%s", (user_id,))
#     user = cursor.fetchone()
#     message1="Data Updated successfully"
#     return render_template('edit.html', user=user, message1=message1)
@app.route('/update/<int:user_id>', methods=['POST'])
def update(user_id):
    # Get the form data
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    # Fetch existing data
    cursor.execute("SELECT name, email, phone FROM user WHERE id=%s", (user_id,))
    user = cursor.fetchone()  # user = (name, email, phone)

    # Check if any changes were made
    if (name, email, phone) == user:
        message1 = "No changes to update!"
    else:
        sql = "UPDATE user SET name=%s, email=%s, phone=%s WHERE id=%s"
        values = (name, email, phone, user_id)
        cursor.execute(sql, values)
        db.commit()
        message1 = "Data updated successfully"

        # Fetch updated data to display
        cursor.execute("SELECT * FROM user WHERE id=%s", (user_id,))
        user = cursor.fetchone()

    return render_template('edit.html', user=user, message1=message1)


if __name__ == "__main__":
    app.run(debug=True)
