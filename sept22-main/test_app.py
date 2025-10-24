import unittest
from app import app, db, Student

class StudentAppTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.close()
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_index_empty(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student', response.data)

    def test_add_student(self):
        response = self.app.post('/add', data={'name': 'Alice', 'marks': '90'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        student = Student.query.filter_by(name='Alice').first()
        self.assertIsNotNone(student)
        self.assertEqual(student.marks, 90)

    def test_edit_student(self):
        student = Student(name='Bob', marks=80)
        db.session.add(student)
        db.session.commit()
        student_id = student.id
        response = self.app.post(f'/edit/{student_id}', data={'name': 'Bob Updated', 'marks': '85'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        student = db.session.get(Student, student_id)
        self.assertEqual(student.name, 'Bob Updated')
        self.assertEqual(student.marks, 85)

    def test_delete_student(self):
        student = Student(name='Charlie', marks=70)
        db.session.add(student)
        db.session.commit()
        student_id = student.id
        response = self.app.get(f'/delete/{student_id}', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        student = db.session.get(Student, student_id)
        self.assertIsNone(student)

    def test_search_name(self):
        db.session.add(Student(name='David', marks=60))
        db.session.add(Student(name='Daisy', marks=65))
        db.session.commit()
        response = self.app.post('/search/name', data={'name': 'Dai'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Daisy', response.data)

    def test_search_marks(self):
        db.session.add(Student(name='Eve', marks=75))
        db.session.commit()
        response = self.app.post('/search/marks', data={'marks': '75'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Eve', response.data)

    def test_max_min_marks(self):
        db.session.add(Student(name='Frank', marks=88))
        db.session.add(Student(name='Grace', marks=92))
        db.session.commit()
        max_response = self.app.get('/maxmarks')
        min_response = self.app.get('/minmarks')
        self.assertIn(b'Grace', max_response.data)
        self.assertIn(b'Frank', min_response.data)

if __name__ == '__main__':
    unittest.main()