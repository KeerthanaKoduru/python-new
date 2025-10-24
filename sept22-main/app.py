from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

# SQLite DB setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)   # Enable migrations

# ORM Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    marks = db.Column(db.Integer, nullable=False)

    # Example: Later we might add -> grade = db.Column(db.String(10))

    def __repr__(self):
        return f"<Student {self.name}> "

# ----------------- ROUTES ----------------- #
@app.route('/')
def index():
    students = Student.query.all()
    return render_template("index.html", students=students)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        marks = request.form['marks']
        new_student = Student(name=name, marks=int(marks))

        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for('index'))
    return render_template("add_student.html")

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)
    if request.method == 'POST':
        student.name = request.form['name']
        student.marks = int(request.form['marks'])
        db.session.commit()
        return redirect(url_for('index'))
    return render_template("edit_student.html", student=student)

@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/get/<int:id>')
def get_student(id):
    student = Student.query.get_or_404(id)
    return render_template("search.html", students=[student], title="Student by ID")

@app.route('/search/name', methods=['POST'])
def search_name():
    name = request.form['name']
    students = Student.query.filter(Student.name.ilike(f"%{name}%")).all()
    return render_template("search.html", students=students, title=f"Search by name: {name}")

@app.route('/search/marks', methods=['POST'])
def search_marks():
    marks = request.form['marks']
    students = Student.query.filter_by(marks=marks).all()
    return render_template("search.html", students=students, title=f"Search by marks: {marks}")

@app.route('/maxmarks')
def max_marks():
    max_val = db.session.query(db.func.max(Student.marks)).scalar()
    students = Student.query.filter_by(marks=max_val).all()
    return render_template("search.html", students=students, title="Maximum Marks")

@app.route('/minmarks')
def min_marks():
    min_val = db.session.query(db.func.min(Student.marks)).scalar()
    students = Student.query.filter_by(marks=min_val).all()
    return render_template("search.html", students=students, title="Minimum Marks")

if __name__ == "__main__":
    app.run(debug=True)
