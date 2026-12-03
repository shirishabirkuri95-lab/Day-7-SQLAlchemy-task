from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Database setup - SQLite
Base = declarative_base()
engine = create_engine("sqlite:///students.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

# Table Model - Python class = Database Table
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    course = Column(String)
    marks = Column(Integer)

    def __repr__(self):
        return f"Student(id={self.id}, name='{self.name}', course='{self.course}', marks={self.marks})"

# Table create cheyadam
Base.metadata.create_all(engine)
print("Table Created Successfully!")

# CREATE - Data Insert
s1 = Student(name="Shirisha", course="Python", marks=95)
s2 = Student(name="Asha", course="Java", marks=88)
session.add_all([s1, s2])
session.commit()
print("Data Inserted!")

# READ - Data Chudatam
print("\n--- All Students ---")
for student in session.query(Student).all():
    print(student)

# UPDATE - Data Update cheyadam
student_to_update = session.query(Student).filter_by(name="Asha").first()
student_to_update.marks = 92
session.commit()
print("\nAsha marks updated to 92!")

# DELETE - Data Delete cheyadam
# session.query(Student).filter_by(name="Asha").delete()
# session.commit()
# print("Deleted!")

print("\nTask Completed Successfully!")
