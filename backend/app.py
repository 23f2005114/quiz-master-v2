from flask import Flask
from flask_bootstrap import Bootstrap
from flask_login import UserMixin, login_user, LoginManager, current_user, logout_user, login_required
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship, DeclarativeBase, Mapped, mapped_column
from datetime import datetime, time
from sqlalchemy import Integer, String, Text, ForeignKey, DateTime, Time, func, and_
from werkzeug.security import generate_password_hash


app=Flask(__name__)
app.config['SECRET_KEY'] = 'Anushka_IITM'
bootstrap=Bootstrap(app)

#Creating database
class Base(DeclarativeBase):
    pass
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz_master2.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

#Creating Tables
#1) User
class User(UserMixin,db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Username: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    Password: Mapped[str] = mapped_column(String(500), nullable=False)
    FullName: Mapped[str] = mapped_column(String(500), nullable=False)
    Qualification: Mapped[str] = mapped_column(String(500), nullable=False)
    DOB: Mapped[datetime]=mapped_column(DateTime,nullable=False)

    #Relationships
    quizzes:Mapped[list["Quiz"]]=relationship("Quiz",back_populates="user")
    subjects:Mapped[list["Subject"]]=relationship("Subject",back_populates="user")
    scores: Mapped[list["Scores"]] = relationship("Scores", back_populates="user")

#2) Subject
class Subject(db.Model):
    __tablename__ = "subjects"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    Description: Mapped[str] = mapped_column(String(500), nullable=False)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=True)

    #Relationships
    chapters: Mapped[list["Chapter"]] = relationship("Chapter", back_populates="subject")
    user:Mapped["User"]=relationship("User",back_populates="subjects")

#3) Chapter
class Chapter(db.Model):
    __tablename__ = "chapters"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Name: Mapped[str] = mapped_column(String(500), nullable=False)
    Description: Mapped[str] = mapped_column(String(500), nullable=False)
    subject_id: Mapped[int]=mapped_column(ForeignKey("subjects.id"))

    #Relationships
    subject: Mapped["Subject"] = relationship("Subject", back_populates="chapters")
    quizzes: Mapped[list["Quiz"]] = relationship("Quiz", back_populates="chapter")


#4) Quiz
class Quiz(db.Model):
    __tablename__ = "quizzes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Title: Mapped[str] = mapped_column(String(500), nullable=False)
    Date_Of_Quiz: Mapped[datetime]=mapped_column(DateTime,nullable=True,default=func.now())
    Time_Duration: Mapped[time] = mapped_column(Time, nullable=True,default=func.current_time())
    Remarks: Mapped[str] = mapped_column(String(500), nullable=True,default="None")
    chapter_id:Mapped[int]=mapped_column(ForeignKey("chapters.id"))
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"),nullable=True)

    # Relationships
    chapter: Mapped["Chapter"] = relationship("Chapter", back_populates="quizzes")
    questions: Mapped[list["Questions"]]=relationship("Questions",back_populates="quiz")
    score:Mapped["Scores"]=relationship("Scores",back_populates="quiz")
    user:Mapped["User"]=relationship("User",back_populates="quizzes")

#5) Questions
class Questions(db.Model):
    __tablename__ = "questions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Question_Statement: Mapped[str] = mapped_column(String(500), nullable=False)
    Option1: Mapped[str] = mapped_column(String(500), nullable=False)
    Option2: Mapped[str] = mapped_column(String(500), nullable=False)
    Option3: Mapped[str] = mapped_column(String(500), nullable=False)
    Option4: Mapped[str] = mapped_column(String(500), nullable=False)
    Correct_Option: Mapped[int]=mapped_column(Integer,nullable=False)
    quiz_id:Mapped[int]=mapped_column(ForeignKey("quizzes.id"))

    #Relationships
    quiz:Mapped["Quiz"]=relationship("Quiz",back_populates="questions")

#6) Scores
class Scores(db.Model):
    __tablename__ = "scores"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    Time_Stamp_Of_Attempt: Mapped[time] = mapped_column(Time, nullable=False)
    Total_Scored: Mapped[int] = mapped_column(Integer,nullable=False)
    quiz_id:Mapped[int]=mapped_column(ForeignKey("quizzes.id"))
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))
    #Relationships
    quiz:Mapped["Quiz"]=relationship("Quiz",back_populates="score")
    user: Mapped["User"] = relationship("User", back_populates="scores")

with app.app_context():
    db.create_all()
    #Admin is created manually after creating the database
    if not User.query.filter_by(Username="admin@gmail.com").first():
        
        admin=User(
            Username="admin@gmail.com",
            Password=generate_password_hash("12345678", method="pbkdf2:sha256", salt_length=8),
            FullName="Admin",
            Qualification="Admin",
            DOB=datetime(2006,3,3)
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin account created.")
if __name__=="__main__":
    app.run(debug=True)