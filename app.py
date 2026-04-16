from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- OOP CLASS ----------------
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = int(marks)

# ---------------- DATA STORAGE ----------------
students = []

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template("index.html", students=students, found=None)

# ---------------- ADD STUDENT ----------------
@app.route('/add', methods=['POST'])
def add():
    try:
        name = request.form.get('name')
        roll = request.form.get('roll')
        marks = request.form.get('marks')

        print("DEBUG:", name, roll, marks)  # helps verify form data

        if name and roll and marks:
            s = Student(name, roll, marks)
            students.append(s)

    except Exception as e:
        print("ERROR:", e)

    return redirect(url_for('home'))

# ---------------- DELETE ----------------
@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(students):
        students.pop(index)
    return redirect(url_for('home'))

# ---------------- SEARCH ----------------
@app.route('/search', methods=['POST'])
def search():
    roll = request.form.get('roll')
    result = None

    for s in students:
        if s.roll == roll:
            result = s
            break

    return render_template("index.html", students=students, found=result)

# ---------------- SORT ----------------
@app.route('/sort')
def sort():
    students.sort(key=lambda x: x.marks, reverse=True)
    return redirect(url_for('home'))

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)