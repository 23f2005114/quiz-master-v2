#Imports
from flask import Flask,request,jsonify,render_template
from flask_cors import CORS
import jwt
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import io
from flask_bootstrap import Bootstrap
from flask_login import UserMixin, login_user, LoginManager, current_user, logout_user, login_required
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship, DeclarativeBase, Mapped, mapped_column
from datetime import datetime, time, timedelta,timezone,date
from sqlalchemy import Integer, String, Text, ForeignKey, DateTime, Time, func, and_,Date
from werkzeug.security import generate_password_hash,check_password_hash
from functools import wraps
from celery import Celery
from celery.schedules import crontab
from flask_mail import Mail, Message
from flask_caching import Cache

#App configs
app=Flask(__name__)
CORS(app, supports_credentials=True)
app.config['SECRET_KEY']='Anushka_IITM'
bootstrap=Bootstrap(app)
app.config['broker_url'] = 'redis://localhost:6379/0'
app.config['result_backend'] = 'redis://localhost:6379/0'
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'quizmaster.app.noreply@gmail.com'
app.config['MAIL_PASSWORD'] = 'qnyp jcxe fvbn dnvj'
app.config['MAIL_DEFAULT_SENDER'] = ('Quiz Master Admin', 'quizmaster.app.noreply@gmail.com')

celery = Celery(app.name, broker=app.config['broker_url'], backend=app.config['result_backend'])
celery.conf.update(app.config)
celery.conf.beat_schedule = {
    'daily-reminder': {
        'task': 'send_daily_reminders',
        'schedule': crontab(hour=10, minute=0),  
    },
    'monthly-report': {
        'task': 'send_monthly_report',
        'schedule': crontab(day_of_month=1, hour=10, minute=0),
    }
}
celery.conf.timezone = 'Asia/Kolkata'

cache = Cache(config={'CACHE_TYPE': 'RedisCache', 'CACHE_REDIS_URL': 'redis://localhost:6379/0'})
cache.init_app(app)

#Creating database
class Base(DeclarativeBase):
    pass
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz_master2.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)
mail = Mail(app)
login_manager=LoginManager()
login_manager.init_app(app)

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
    LastLogin: Mapped[datetime] = mapped_column(DateTime, nullable=True)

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
    chapters: Mapped[list["Chapter"]] = relationship("Chapter", back_populates="subject",cascade="all, delete")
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
    quizzes: Mapped[list["Quiz"]] = relationship("Quiz", back_populates="chapter",cascade="all, delete")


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
    questions: Mapped[list["Questions"]]=relationship("Questions",back_populates="quiz",cascade="all, delete")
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
    Time_Stamp_Of_Attempt: Mapped[datetime] = mapped_column(DateTime, nullable=False)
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


#Route protector
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token:
            return {"message": "Token missing"}, 403
        try:
            data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])
            current_user = User.query.get(data["user_id"])
        except:
            return {"message": "Token invalid or expired"}, 401
        return f(current_user, *args, **kwargs)
    return decorated

#Celery Tasks
#1) Send Reminders
@celery.task(name="send_daily_reminders")
def send_daily_reminders():
    from app import app, db, mail, User, Quiz
    from flask_mail import Message
    from datetime import date

    try:
        print("Task started: SENDING DAILY REMINDERS....")
        with app.app_context():
            print("Inside Flask app context")

            users=list(db.session.execute(db.select(User)).scalars())
            users=[i for i in users if i.Username!="admin@gmail.com"]
            today=date.today()

            for i in users:
                print(f"Checking user: {i.Username}")
                inactive = i.LastLogin.date() != today if i.LastLogin else True

                quizzes=list(db.session.execute(db.select(Quiz).where(func.date(Quiz.Date_Of_Quiz)==today)).scalars())

                if inactive and quizzes:
                    titles = "\n".join(q.Title for q in quizzes)
                    msg=Message(
                        subject="📢 Daily Reminder from Quiz Master",
                        recipients=[i.Username],
                        body = (
                            f"Hi {i.FullName},\n\n"
                            f"Quizzes scheduled today on Quiz Master:\n"
                            f"{titles}\n\n"
                            f"Don't miss it! Login and attempt them 😊\n\n"
                            f"All the best! 🎉\n"
                            
                        )
                    )
                    print(f"Sending reminder to: {i.Username}")
                    mail.send(msg)

            print("Daily reminder task completed!")

    except Exception as e:
        print("EXCEPTION CAUGHT:",repr(e))
        import traceback
        traceback.print_exc()
        raise e

#2) Send monthly Reports
@celery.task(name="send_monthly_report")
def send_monthly_report():
    from app import app, db, mail, User, Scores, Quiz
    from flask_mail import Message
    from datetime import datetime, timedelta

    try:
        print("Task started: SENDING MONTHLY REPORT!")
        with app.app_context():
            print("Inside Flask app context")

            today=datetime.now(timezone.utc)
            start_of_month=datetime(today.year,today.month,1)
            prev_month=start_of_month-timedelta(days=1)
            start_last_month=datetime(prev_month.year,prev_month.month,1)
            end_last_month = datetime(today.year, today.month,1)
            month_year=start_last_month.strftime("%B %Y")

            users=list(db.session.execute(db.select(User)).scalars())
            users=[i for i in users if i.Username!="admin@gmail.com"]

            for i in users:
                scores=list(db.session.execute(db.select(Scores).where(and_(Scores.user_id==i.id,Scores.Time_Stamp_Of_Attempt>=start_last_month,Scores.Time_Stamp_Of_Attempt<end_last_month))).scalars())
                total=len(scores)
                avg_score=round(sum(s.Total_Scored for s in scores) / total, 2) if total > 0 else 0
                highest = max((s.Total_Scored for s in scores), default=0)
                print(f"{i.FullName} => {total} quizzes found")
                for s in scores:
                    print(f" - Quiz ID: {s.quiz_id}, Score: {s.Total_Scored}, Time: {s.Time_Stamp_Of_Attempt}")
                data = []
                for x in scores:
                    quiz=db.session.execute(db.select(Quiz).where(Quiz.id==x.quiz_id)).scalar()
                    data.append({
                        'quiz_title': quiz.Title if quiz else 'Unknown Quiz',
                        'score': x.Total_Scored
                   })

                html_body=render_template("monthly_report.html",name=i.FullName,total=total,average=avg_score,highest=highest,scores=data,now=datetime.now,month_year=month_year)

                msg=Message(
                    subject="📊 Your Monthly Performance Report from Quiz Master",
                    recipients=[i.Username],
                    html=html_body
                )
                print(f"Sending monthly report to: {i.Username}")
                mail.send(msg)

    except Exception as e:
        print("EXCEPTION CAUGHT:", repr(e))
        import traceback
        traceback.print_exc()
        raise e

#3)Send Admin CSV
@celery.task(name="export_admin_csv")
def export_admin_csv():
    from app import db, User, Scores
    import csv, os
    from datetime import datetime

    try:
        with app.app_context():
            file=f"admin_report_{datetime.now().strftime('%d-%b-%Y_%I-%M-%p')}.csv"
            path=os.path.join("exports",file) 

            with open(path, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["User ID", "Username","Full Name", "Quizzes Taken", "Average Score"])

                users=list(db.session.execute(db.select(User)).scalars())
                users=[i for i in users if i.Username!="admin@gmail.com"]

                for i in users:
                    scores=list(db.session.execute(db.select(Scores).where(Scores.user_id == i.id)).scalars())

                    if len(scores):
                        sum=0
                        for x in scores:
                            sum+=x.Total_Scored
                        avg_score=(sum)/len(scores)
                        quizzes_taken=len(scores)
                    else:
                        avg_score=0
                        quizzes_taken=0

                    writer.writerow([i.id,i.Username,i.FullName,quizzes_taken,round(avg_score,2)])

            msg=Message(subject="Admin Quiz CSV Export",
                recipients=["quizmaster.app.noreply@gmail.com"],
                body="Hello Admin! The User CSV report is attached in this email.")
            msg.attach(filename=file,content_type="text/csv",data=open(path,"rb").read())
            
            mail.send(msg)

    except Exception as e:
        print("EXCEPTION CAUGHT: ", e)
        raise e


#Flask API Routes

#1)subjects

@cache.cached(timeout=60)
@app.route('/flaskapi/get-subjects-chapters',methods=['GET'])
@token_required
def flaskapi_getsubjects_chapters(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    subjects = list(db.session.execute(db.select(Subject)).scalars())
    result=[]
    for i in subjects:
        chapters=list(db.session.execute(db.select(Chapter).where(Chapter.subject_id==i.id)).scalars())
        chps=[{"id": x.id,"name": x.Name,"description": x.Description} for x in chapters]
        result.append({"id":i.id,"name":i.Name,"description": i.Description,"chapters":chps})

    return result,200

@app.route('/flaskapi/add-subject',methods=['POST'])
@token_required
def flaskapi_addsubject(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    data=request.get_json()
    name=data.get('name')
    description=data.get('description')
    if not name or not description:
        return {"message": "Both name and description are required"}, 400
    new_subject=Subject(Name=name,Description=description)
    db.session.add(new_subject)
    db.session.commit()
    cache.delete_memoized(flaskapi_getsubjects)
    cache.delete_memoized(flaskapi_getsubjects_chapters)
    return {'message':"Subject created successfully"},201


@app.route('/flaskapi/delete-subject/<int:subject_id>',methods=['DELETE'])
@token_required
def flaskapi_deletesubject(current_user,subject_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    subject=db.session.execute(db.select(Subject).where(Subject.id==subject_id)).scalar()
    db.session.delete(subject)
    
    db.session.commit()
    cache.delete_memoized(flaskapi_getsubjects_chapters)
    cache.delete_memoized(flaskapi_getsubjects)
    
    
    return {'message':"Subject deleted"},200

#2)chapters
@app.route('/flaskapi/add-chapter/<int:subject_id>',methods=['POST'])
@token_required
def flaskapi_addchapter(current_user,subject_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    data=request.get_json()
    name=data.get('name')
    description=data.get('description')
    if not name or not description:
        return {"message": "Both name and description are required"}, 400
    new_chapter=Chapter(Name=name,Description=description,subject_id=subject_id)
    db.session.add(new_chapter)
    db.session.commit()
    cache.delete_memoized(flaskapi_getsubjects_chapters)
    return {'message':"Chapter created successfully"},201

@app.route('/flaskapi/edit-chapter/<int:chapter_id>',methods=['PUT'])
@token_required
def flaskapi_editchapter(current_user,chapter_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    data=request.get_json()
    name=data.get('name')
    description=data.get('description')
    chapter=db.session.execute(db.select(Chapter).where(Chapter.id==chapter_id)).scalar()
    old_name=chapter.Name
    old_description=chapter.Description
    chapter.Name=old_name if name == "" else name
    chapter.Description = old_description if description == "" else description
    db.session.commit()
    cache.delete_memoized(flaskapi_getsubjects_chapters)
    
    
    return {'message':"Chapter updated"},200

@app.route('/flaskapi/delete-chapter/<int:chapter_id>',methods=['DELETE'])
@token_required
def flaskapi_deletechapter(current_user,chapter_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    chapter=db.session.execute(db.select(Chapter).where(Chapter.id==chapter_id)).scalar()
    db.session.delete(chapter)
    db.session.commit()
    cache.delete_memoized(flaskapi_getsubjects_chapters)
    return {'message':"Chapter deleted"},200

#3)Quizzes

@cache.cached(timeout=120)
@app.route('/flaskapi/get-quizzes-questions',methods=['GET'])
@token_required
def flaskapi_getquizzes_questions(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    quizzes = list(db.session.execute(db.select(Quiz)).scalars())
    result=[]
    for i in quizzes:
        questions=list(db.session.execute(db.select(Questions).where(Questions.quiz_id==i.id)).scalars())
        ques=[{"id": x.id,"question_statement": x.Question_Statement,"option1": x.Option1,"option2": x.Option2,"option3": x.Option3,"option4": x.Option4,"correct_option":f"Option {x.Correct_Option}" if x.Correct_Option in [1, 2, 3, 4] else "Not specified"} for x in questions]
        result.append({"id":i.id,"title":i.Title,"date_of_quiz": i.Date_Of_Quiz.strftime("%d-%m-%Y"),"time_duration": i.Time_Duration.strftime("%H:%M"),"remarks": i.Remarks,"questions":ques,"chapter_id":i.chapter_id})

    return jsonify(result),200

@app.route('/flaskapi/add-quiz',methods=['POST'])
@token_required
def flaskapi_addquiz(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    data=request.get_json()
    title=data.get('title')
    remarks=data.get('remarks')
    chapter_id=data.get('chapter_id')
    chapter=db.session.execute(db.select(Chapter).where(Chapter.id==chapter_id)).scalar()
    if not all([title, data.get("date_of_quiz"),data.get("time_duration"), remarks, chapter_id]):
        return {"message": "All fields are required"}, 400
    if not chapter:
        return {"message": f"No chapter with ID {chapter_id}"}, 400
    
    date_of_quiz=datetime.strptime(data.get("date_of_quiz"), "%Y-%m-%d")
    time_duration=datetime.strptime(data.get("time_duration"), "%H:%M").time()
    
    
    new_quiz=Quiz(Title=title,Date_Of_Quiz=date_of_quiz,Time_Duration=time_duration,Remarks=remarks,chapter_id=chapter_id)
    db.session.add(new_quiz)
    db.session.commit()
    cache.delete_memoized(flaskapi_getquizzes_questions)
    return {'message':"Quiz created successfully"},201

@app.route('/flaskapi/delete-quiz/<int:quiz_id>',methods=['DELETE'])
@token_required
def flaskapi_deletequiz(current_user,quiz_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    quiz=db.session.execute(db.select(Quiz).where(Quiz.id==quiz_id)).scalar()
    scores=list(db.session.execute(db.select(Scores).where(Scores.quiz_id==quiz.id)).scalars())
   
    
    if(scores):
           return{ "message":"This quiz has already been attempted by users and cannot be deleted!"}
   
            
    db.session.delete(quiz)
    db.session.commit()
    
    
    cache.delete_memoized(flaskapi_getquizzes_questions)
    return {'message':"Quiz Deleted!"},200

#4)Questions

@app.route('/flaskapi/add-question/<int:quiz_id>',methods=['POST'])
@token_required
def flaskapi_addquestion(current_user,quiz_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    scores=list(db.session.execute(db.select(Scores).where(Scores.quiz_id==quiz_id)).scalars())
   
    
    if(scores):
           return{ "message":"Quiz already attempted! Cannot add question"},400
    data=request.get_json()
    question_statement=data.get('question_statement')
    option1=data.get('option1')
    option2=data.get('option2')
    option3=data.get('option3')
    option4=data.get('option4')
    correct_option=int(data.get('correct_option',1))
    if not all([question_statement, option1,option2, option3,option4,correct_option]):
        return {"message": "All fields are required"}, 400 
    new_question=Questions(Question_Statement=question_statement,Option1=option1,Option2=option2,Option3=option3,Option4=option4,Correct_Option=correct_option,quiz_id=quiz_id)   
    db.session.add(new_question)
    db.session.commit()
    cache.delete_memoized(flaskapi_getquizzes_questions)
    return {'message':"Question created successfully"},201

@app.route('/flaskapi/edit-question/<int:question_id>',methods=['PUT'])
@token_required
def flaskapi_editquestion(current_user,question_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    question=db.session.execute(db.select(Questions).where(Questions.id==question_id)).scalar()
    scores=list(db.session.execute(db.select(Scores).where(Scores.quiz_id==question.quiz_id)).scalars())
   
    
    if(scores):
           return{ "message":"Quiz already attempted! Cannot edit question"},400
    data=request.get_json()
    question_statement=data.get('question_statement')
    option1=data.get('option1')
    option2=data.get('option2')
    option3=data.get('option3')
    option4=data.get('option4')
    correct_option_raw=data.get('correct_option')
    try:
        correct_option=int(correct_option_raw) if correct_option_raw is not None else None
    except ValueError:
        correct_option=None
    
    old_question_statement=question.Question_Statement
    old_option1=question.Option1
    old_option2=question.Option2
    old_option3=question.Option3
    old_option4 = question.Option4
    
    question.Question_Statement=old_question_statement if question_statement == "" else question_statement
    question.Option1 = old_option1 if option1 == "" else option1
    question.Option2 = old_option2 if option2 == "" else option2
    question.Option3 = old_option3 if option3 == "" else option3
    question.Option4 = old_option4 if option4 == "" else option4
    if correct_option is not None and correct_option in [1, 2, 3, 4]:
       question.Correct_Option = correct_option
    db.session.commit()
    cache.delete_memoized(flaskapi_getquizzes_questions)
    return {'message':"Question updated"},200

@app.route('/flaskapi/delete-question/<int:question_id>',methods=['DELETE'])
@token_required
def flaskapi_deletequestion(current_user,question_id):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    question=db.session.execute(db.select(Questions).where(Questions.id==question_id)).scalar()
    scores=list(db.session.execute(db.select(Scores).where(Scores.quiz_id==question.quiz_id)).scalars())
   
    
    if(scores):
           return{ "message":"Quiz already attempted! Cannot delete question"},400
    db.session.delete(question)
    db.session.commit()
    cache.delete_memoized(flaskapi_getquizzes_questions)
    return {'message':"Question deleted"},200

#5)Users
@cache.cached(timeout=60)
@app.route('/flaskapi/get-users',methods=['GET'])
@token_required
def flaskapi_getusers(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    users=db.session.execute(db.select(User)).scalars()
    result=[]
    for i in users:
        if(i.id!=1):

           result.append({"id":i.id,"username":i.Username,"full_name": i.FullName,"qualification":i.Qualification,"dob":i.DOB.strftime("%d-%m-%Y"),"last_login":i.LastLogin.strftime("%d-%m-%Y at %I:%M:%S %p") if i.LastLogin else "Not logged in yet"})

    return jsonify(result),200



@cache.cached(timeout=60)
@app.route('/flaskapi/get-subjects',methods=['GET'])
@token_required
def flaskapi_getsubjects(current_user):
    
    subjects = list(db.session.execute(db.select(Subject)).scalars())
    result=[]
    for i in subjects:
        
        result.append({"id":i.id,"name":i.Name,"description": i.Description})

    return result,200

@app.route('/flaskapi/choose-subject/<int:subject_id>',methods=['GET'])
@token_required
def flaskapi_choosesubject(current_user,subject_id):
    
    chapters = list(db.session.execute(db.select(Chapter).where(Chapter.subject_id == subject_id)).scalars())
    result=[]
    for i in chapters:
        
        result.append({"id":i.id,"name":i.Name,"description": i.Description})

    return result,200

@app.route('/flaskapi/choose-chapter/<int:chapter_id>',methods=['GET'])
@token_required
#This API ensures that the user can attempt a quiz only once and only upcomming quizzes are shown to the user
def flaskapi_choosechapter(current_user,chapter_id):
    questions=[]
    attempted_quizzes=list(db.session.execute(db.select(Scores).where(Scores.user_id==current_user.id)).scalars())
    attempted_quizzes_id=[]
    for i in attempted_quizzes:

        attempted_quizzes_id.append(i.quiz_id)
    quizzes = list(db.session.execute(db.select(Quiz).where(and_(Quiz.chapter_id == chapter_id, Quiz.Date_Of_Quiz >= datetime.combine(date.today(), datetime.min.time())))).scalars())
    quizzes = [q for q in quizzes if q.id not in attempted_quizzes_id]
    result=[]
    for i in quizzes:
        
        result.append({"id": i.id,"title": i.Title,"date_of_quiz": i.Date_Of_Quiz.strftime("%Y-%m-%d"),"time_duration": i.Time_Duration.strftime("%H:%M")})
    
    for i in quizzes:
        ques=list(db.session.execute(db.select(Questions).where(Questions.quiz_id==i.id)).scalars())
        questions.append(len(ques))
    return jsonify({"quizzes":result,"no_of_questions":questions}),200

@app.route("/flaskapi/get-questions/<int:quiz_id>", methods=["GET"])
@token_required
def flaskapi_getquestions(current_user,quiz_id):
    chosen_quiz = db.session.execute(db.select(Quiz).where(Quiz.id == quiz_id)).scalar()
    if chosen_quiz.Date_Of_Quiz.date() == datetime.now().date():

        questions = list(db.session.execute(db.select(Questions).where(Questions.quiz_id==quiz_id)).scalars())
        result=[]
        for i in questions:
            result.append({"id": i.id,"question_statement": i.Question_Statement,"option1": i.Option1,"option2": i.Option2,"option3": i.Option3,"option4": i.Option4})
        return result, 200
    else:
        return {"message": "You can only attempt the quiz on the scheduled date."}, 403

@app.route("/flaskapi/submit-quiz/<int:quiz_id>",methods=["POST"])
@token_required
def flaskapi_submit_quiz(current_user,quiz_id):
    submit_time=datetime.now()
    data=request.get_json()
    answers=data.get("answers",[])
    

    total_score = sum(1 for i in answers if i.get("correct")==True)
    new_score = Scores(Time_Stamp_Of_Attempt=submit_time,Total_Scored=total_score,quiz_id=quiz_id, user_id=current_user.id)
    db.session.add(new_score)
    db.session.commit()

    return jsonify({"message": "Score submitted successfully","total_score": total_score}), 201

@app.route('/flaskapi/check-answer',methods=["POST"])
@token_required
def flaskapi_checkanswer(current_user):
    data = request.get_json()
    question_id=data.get("question_id")
    selected_option=data.get("selected_option")

    question =db.session.execute(db.select(Questions).where(Questions.id==question_id)).scalar()

    is_correct = question.Correct_Option == selected_option
    return {"correct": is_correct}, 200

@app.route('/flaskapi/get-quiz/<int:quiz_id>',methods=['GET'])
@token_required
def flaskapi_getquiz(current_user,quiz_id):
    
    quiz = db.session.execute(db.select(Quiz).where(Quiz.id == quiz_id)).scalar()
    
    result=[{"id": quiz.id,"title": quiz.Title,"date_of_quiz": quiz.Date_Of_Quiz.strftime("%Y-%m-%d"),"time_duration": quiz.Time_Duration.strftime("%H:%M")}]

    return jsonify(result),200


@app.route('/flaskapi/get-scores',methods=['GET'])
@token_required
def flaskapi_getscores(current_user):
    scores=list(db.session.execute(db.select(Scores).where(Scores.user_id==current_user.id).order_by(Scores.Time_Stamp_Of_Attempt.desc())).scalars())

    result=[]
    for i in scores:
        quiz=db.session.execute(db.select(Quiz).where(Quiz.id==i.quiz_id)).scalar()
        
        questions=len(list(db.session.execute(db.select(Questions).where(Questions.quiz_id==i.quiz_id)).scalars()))
        
        result.append({"id": i.id,"quiz_id":i.quiz_id,"title": quiz.Title,"date_of_quiz": quiz.Date_Of_Quiz.strftime("%d-%m-%Y"),"total_score":i.Total_Scored,"out_of":questions})

    return jsonify(result),200

@app.route('/flaskapi/get-review/<int:quiz_id>',methods=['GET'])
@token_required
def flaskapi_getreview(current_user,quiz_id):
    quiz=db.session.execute(db.select(Quiz).where(Quiz.id==quiz_id)).scalar()
    score=db.session.execute(db.select(Scores).where(and_(Scores.user_id == current_user.id, Scores.quiz_id == quiz_id))).scalar()
    questions = list(db.session.execute(db.select(Questions).where(Questions.quiz_id == quiz_id)).scalars())
    count=len(questions)
    result=[]
    for i in questions:
        result.append({"question_statement": i.Question_Statement,"options": [i.Option1, i.Option2, i.Option3, i.Option4],"correct_option": i.Correct_Option,})


    return jsonify({"title": quiz.Title,"attempted_on": score.Time_Stamp_Of_Attempt.strftime("%d-%m-%Y"),"submit_time": score.Time_Stamp_Of_Attempt.strftime("%I:%M:%S %p"),"total_score": score.Total_Scored,"questions": result,"out_of":count}),200


@app.route('/flaskapi/get-name',methods=['GET'])
@token_required
def flaskapi_getname(current_user):
    return {"name":current_user.FullName},200

@app.route('/flaskapi/search',methods=['GET'])
@token_required
def flaskapi_search(current_user):
    query=request.args.get('query', '').strip().lower()
    type=request.args.get('type', '')
    if not query:
        return {"message":"Please enter a search term."},400


    if type=="subjects":
        results=db.session.execute(db.select(Subject).where(func.lower(Subject.Name)==query)).scalar()
        if(results):

           return {"id":results.id,"name":results.Name,"description":results.Description},200
        else:
            return {"message":"No Results Found!"},404
        
    elif type=="quizzes":
        results = db.session.execute(db.select(Quiz).where(func.lower(Quiz.Title)==query)).scalar()
        if(results):

           return {"id":results.id,"title": results.Title,"date_of_quiz": results.Date_Of_Quiz.strftime("%Y-%m-%d")}
        else:
           return {"message":"No Results Found!"},404
        
    elif type=="users":
        results = db.session.execute(db.select(User).where(func.lower(User.FullName)==query)).scalar()
        if(results):

           return {"id":results.id,"username": results.Username,"full_name": results.FullName,"qualification":results.Qualification,"dob":results.DOB.strftime("%Y-%m-%d")}
        else:
            return {"message":"No Results Found!"},404
    elif type=="questions":
        
        results = db.session.execute(db.select(Questions).where(func.lower(Questions.Question_Statement)==query)).scalar()
        if(results):

            return {"id":results.id,"question_statement": results.Question_Statement,"option1": results.Option1,"option2": results.Option2,"option3": results.Option3,"option4": results.Option4,"correct_option": "Option "+str(results.Correct_Option)}
        else:
            return {"message":"No Results Found!"},404
    else:
        return {"message":"Invalid Search Type"},404

@cache.cached(timeout=60, key_prefix=lambda: f"user_summary_{current_user.id}")
@app.route('/flaskapi/user-summary',methods=['GET'])
@token_required
def flaskapi_summary(current_user):
    user_id=current_user.id
    if list(db.session.execute(db.select(Scores).where(Scores.user_id == user_id)).scalars())==[]:
        return jsonify({"quiz_attempted": "NO"}), 200


    query=(db.select(Subject.Name, func.count(Quiz.id)).join(Chapter, Subject.id == Chapter.subject_id).join(Quiz, Chapter.id == Quiz.chapter_id).join(Scores, Quiz.id == Scores.quiz_id).where(Scores.user_id == user_id).group_by(Subject.Name))
    subject_data=db.session.execute(query).all()

    subjects=[row[0] for row in subject_data]
    quiz_counts = [row[1] for row in subject_data]


    query=(db.select(func.strftime('%m', Quiz.Date_Of_Quiz), func.count(Quiz.id)).join(Scores, Quiz.id == Scores.quiz_id).where(Scores.user_id == user_id).group_by(func.strftime('%m', Quiz.Date_Of_Quiz)))

    month_data = db.session.execute(query).all()

    months=[row[0] for row in month_data]
    month_counts=[row[1] for row in month_data]


    subject_chart=generate_bar_chart(subjects, quiz_counts)
    month_chart=generate_pie_chart(months, month_counts)

    return jsonify({"quiz_attempted": "YES","bar_chart": subject_chart,"pie_chart": month_chart}), 200

def generate_bar_chart(subjects, counts):

    plt.figure(figsize=(4, 4))
    plt.bar(subjects, counts, color=['blue', 'green', 'pink'])
    plt.xlabel("Subjects")
    plt.ylabel("No. of Quizzes")
    plt.title("Subject-wise No. of Quizzes")

    return save_plot_to_base64()


def generate_pie_chart(labels, sizes):

    plt.figure(figsize=(4, 4))
    plt.pie(sizes, labels=labels, autopct='%1.0f%%', colors=['#FF9999', '#66B2FF', '#99FF99'])
    plt.title("Month-wise No. of Quizzes Attempted")

    return save_plot_to_base64()


def save_plot_to_base64():

    img = io.BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

#6)Celery  API Routes
@app.route("/flaskapi/run-daily",methods=['POST'])
@token_required
def flaskapi_rundaily(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    
    send_daily_reminders.delay()
    return jsonify({"message": "Daily reminders sent successfully!"}),200

@app.route("/flaskapi/run-monthly",methods=['POST'])
@token_required
def flaskapi_runmonthly(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    
    send_monthly_report.delay()
    return jsonify({"message": "Monthly reports sent successfully!"}),200

@app.route("/flaskapi/admin-csv", methods=["POST"])
@token_required
def flaskapi_admincsv(current_user):
    if current_user.Username != "admin@gmail.com":
        return {"message": "Unauthorized"}, 403
    

    export_admin_csv.delay()
    return jsonify({"message": "CSV sent to Admin Mailbox successfully!"}),200


#7) Login and Register
@app.route('/flaskapi/login',methods=['POST'])
def flaskapi_login():
    data=request.get_json()
    username=data.get('username')
    password=data.get('password')
    if not username or not password:
        return {"message": "Both Username and password is required."}, 400

    result=db.session.execute(db.select(User).where(User.Username==username))
    result=result.scalar()
    if(result):
        

        logged_user=result
        if check_password_hash(logged_user.Password,password):
            logged_user.LastLogin=datetime.now()
            db.session.commit()
            print(logged_user)
            cache.delete_memoized(flaskapi_getusers)
            token=jwt.encode({"user_id": logged_user.id,"exp": datetime.now(timezone.utc) + timedelta(hours=1) + timedelta(hours=1)}, app.config["SECRET_KEY"], algorithm="HS256")
            return {"token": token, "role": "admin" if logged_user.Username=="admin@gmail.com" else "user","message":"Login Successfull"}, 200
        else:
            return {"message": "Incorrect password!! Please try again!!"}, 401
        
            
    else:
        return {"message": "This username does not exists!! Register instead"}, 401


@app.route('/flaskapi/register',methods=['POST'])
def flaskapi_register():
    data=request.get_json()
    username=data.get('username')
    password=data.get('password')
    full_name=data.get("fullName")
    qualification=data.get("qualification")
    dob=data.get("dob")
    if not all([username, password, full_name, qualification, dob]):
        return {"message": "All fields are required."}, 400

    result=db.session.execute(db.select(User).where(User.Username==username))
    
    if(result.scalar()):
         return {"message": "You have already registered with that email, login instead!"}, 409
       
       
        
    else:
       
        hashed_password = generate_password_hash(password, "pbkdf2:sha256", 10)
        new_user = User(Username=username,Password=hashed_password, FullName=full_name,Qualification=qualification,DOB=datetime.strptime(dob, "%Y-%m-%d"))
        db.session.add(new_user)
        db.session.commit()
        cache.delete_memoized(flaskapi_getusers)

        return {"message": "Registration successful, Please Login"}, 200


if __name__=="__main__":
    app.run(debug=True)