from flask import Flask, request, render_template

app = Flask(__name__)  # ✅ Use __name__ instead of name

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        #TODO: Store the user data in a database or file
        return render_template('success.html')  # ✅ This is for POST success
    return render_template('register.html')  # ✅ This is for GET request

if __name__ == '__main__':  # ✅ Proper condition to run the app
    app.run(host='0.0.0.0')
