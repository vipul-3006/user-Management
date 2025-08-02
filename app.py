from flask import Flask, render_template, request, redirect

app = Flask(__name__)

users = ["Alice", "Bob", "Charlie"]

@app.route('/')
def home():
    return render_template('index.html', users=users)

@app.route('/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        name = request.form['username']
        if name:
            users.append(name)
        return redirect('/')
    return render_template('add_user.html')

@app.route('/delete/<name>')
def delete_user(name):
    if name in users:
        users.remove(name)
    return redirect('/')

if __name__ == '_main_':
    app.run(host="0.0.0.0", port=5009, debug=True)