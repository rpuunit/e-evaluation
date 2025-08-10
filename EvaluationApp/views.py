from django.shortcuts import render
from datetime import datetime
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
import os
import pymysql
import pyttsx3
import threading

global username, questionList, flag

question_count = 0
current_count = 0
flag = False

def speak(speech):
    pyttsx3.speak(speech) 

def WriteExamAction(request):
    if request.method == 'POST':
        global question_count, current_count, questionList, username, flag
        page = "WriteExam.html"
        current_count += 1
        print(str(question_count)+" "+str(current_count))
        if flag:
            flag = False
            page = "CandidateScreen.html"
            speech = "Congrats! You completed all your questions answers"
            output = "<font size=3 color=blue>Congrats! You completed all your questions answers</font>"
            question_count = 0
            current_count = 0
            questionList.clear()
        if current_count == question_count:
            answer = request.POST.get('t1', False)
            flag = True
            question = questionList[current_count-1]
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO evaluation VALUES('"+username+"','"+question[1]+"','"+question[6]+"','"+answer.upper()+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            page = "CandidateScreen.html"
            speech = "Congrats! You completed all your questions answers"
            output = "<font size=3 color=blue>Congrats! You completed all your questions answers</font>"
            question_count = 0
            current_count = 0
            questionList.clear()
        else:
            answer = request.POST.get('t1', False)
            question = questionList[current_count-1]
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO evaluation VALUES('"+username+"','"+question[1]+"','"+question[6]+"','"+answer.upper()+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            question = questionList[current_count]
            speech = "Question Number is "+str(current_count+1)
            speech += "Question is "+question[1]
            speech += "Option A is "+question[2]
            speech += "Option B is "+question[3]
            speech += "Option C is "+question[4]
            speech += "Option D is "+question[5]
            speech += "Please write your correct answer in this page and press button"
            output = '<tr><td><font size="4" color="black">Question = '+question[1]+'</font></td></tr>'
            output += '<tr><td><font size="3" color="black">Option A : '+question[2]+'</font></td></tr>'
            output += '<tr><td><font size="3" color="black">Option B : '+question[3]+'</font></td></tr>'
            output += '<tr><td><font size="3" color="black">Option C : '+question[4]+'</font></td></tr>'
            output += '<tr><td><font size="3" color="black">Option D : '+question[5]+'</font></tr>'
            output += '<tr><td><font size="3" color="black">Your Answer </td><td><input type="text" name="t1" size="30"/></td></tr>'
        thread = threading.Thread(target=speak, args=(speech,))
        thread.start()   
        context= {'data':output}        
        return render(request,page, context)        

def WriteExam(request):
    if request.method == 'GET':
        global question_count, current_count, questionList
        if question_count == 0 and current_count == 0:
            questionList = []
            con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
            with con:
                cur = con.cursor()
                cur.execute("select * FROM questions")
                rows = cur.fetchall()
                for row in rows:
                    questionList.append([row[0], row[1], row[2], row[3], row[4], row[5], row[6]])
                    question_count += 1
        print(question_count)
        question = questionList[current_count]
        speech = "Question Number is "+str(current_count+1)
        speech += "Question is "+question[1]
        speech += "Option A is "+question[2]
        speech += "Option B is "+question[3]
        speech += "Option C is "+question[4]
        speech += "Option D is "+question[5]
        speech += "Please write your correct answer in this page and press button"
        output = '<tr><td><font size="4" color="black">Question = '+question[1]+'</font></td></tr>'
        output += '<tr><td><font size="3" color="black">Option A : '+question[2]+'</font></td></tr>'
        output += '<tr><td><font size="3" color="black">Option B : '+question[3]+'</font></td></tr>'
        output += '<tr><td><font size="3" color="black">Option C : '+question[4]+'</font></td></tr>'
        output += '<tr><td><font size="3" color="black">Option D : '+question[5]+'</font></tr>'
        output += '<tr><td><font size="3" color="black">Your Answer </td><td><input type="text" name="t1" size="30"/></td></tr>'
        page = "WriteExam.html"
        thread = threading.Thread(target=speak, args=(speech,))
        thread.start()
        context= {'data':output}        
        return render(request,page, context)            

def getMarks(candidate):
    marks = 0
    count = 0
    con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
    with con:
        cur = con.cursor()
        cur.execute("select * FROM evaluation where username='"+candidate+"'")
        rows = cur.fetchall()
        for row in rows:
            if row[2] == row[3]:
                marks += 1
            count += 1
    if marks > 0:
        marks = (marks/count) * 100
    return round(marks, 2)

def ViewMarks(request):
    if request.method == 'GET':
        global username
        output = '<table border=1 align=center>'
        output+='<tr><th><font size=3 color=black>Candidate Name</font></th>'
        output+='<th><font size=3 color=black>Obtained Marks</font></th></tr>'
        marks = 0
        count = 0
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username FROM register")
            rows = cur.fetchall()
            for row in rows:
                marks = getMarks(row[0])
                output+='<tr><td><font size=3 color=black>'+row[0]+'</font></td>'
                output+='<td><font size=3 color=black>'+str(marks)+'</font></td></tr>'                
        output += "</table><br/><br/><br/><br/>"
        context= {'data':output}        
        return render(request,'AdminScreen.html', context)

def ViewQuestions(request):
    if request.method == 'GET':
        output = '<table border=1 align=center>'
        output+='<tr><th><font size=3 color=black>Question ID</font></th>'
        output+='<th><font size=3 color=black>Question</font></th>'
        output+='<th><font size=3 color=black>Option A</font></th>'
        output+='<th><font size=3 color=black>Option B</font></th>'
        output+='<th><font size=3 color=black>Option C</font></th>'
        output+='<th><font size=3 color=black>Option D</font></th>'
        output+='<th><font size=3 color=black>Correct Answer</font></th>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * FROM questions")
            rows = cur.fetchall()
            for row in rows:
                output+='<tr><td><font size=3 color=black>'+str(row[0])+'</font></td>'
                output+='<td><font size=3 color=black>'+row[1]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[2]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[3]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[4]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[5]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[6]+'</font></td></tr>'
        output += "</table><br/><br/><br/><br/>"
        context= {'data':output}        
        return render(request,'AdminScreen.html', context)

def ViewStudentMarks(request):
    if request.method == 'GET':
        global username
        output = '<table border=1 align=center>'
        output+='<tr><th><font size=3 color=black>Question</font></th>'
        output+='<th><font size=3 color=black>Correct Answer</font></th>'
        output+='<th><font size=3 color=black>Student Answer</font></th>'
        output+='<th><font size=3 color=black>Obtained Marks</font></th></tr>'
        marks = 0
        count = 0
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * FROM evaluation where username='"+username+"'")
            rows = cur.fetchall()
            for row in rows:
                output+='<tr><td><font size=3 color=black>'+row[1]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[2]+'</font></td>'
                output+='<td><font size=3 color=black>'+row[3]+'</font></td>'
                if row[2] == row[3]:
                    output+='<td><font size=4 color=green>1</font></td></tr>'
                    marks += 1
                else:
                    output+='<td><font size=4 color=red>0</font></td></tr>'
                count += 1
        if marks > 0:
            output +='<tr><td><font size=3 color=black>Total Marks Secured = '+str(round(marks/count, 2) * 100)+'</font></td>'
        else:
            output += '<tr><td><font size=3 color=black>Total Marks Secured = 0</font></td>' 
        output += "</table><br/><br/><br/><br/>"
        context= {'data':output}        
        return render(request,'CandidateScreen.html', context)

def AddQuestionAction(request):
    if request.method == 'POST':
        global questionList
        question = request.POST.get('t1', False)
        optiona = request.POST.get('t2', False)
        optionb = request.POST.get('t3', False)
        optionc = request.POST.get('t4', False)
        optiond = request.POST.get('t5', False)
        correct = request.POST.get('t6', False)
        qid = 0
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select max(question_id) FROM questions")
            rows = cur.fetchall()
            for row in rows:
                qid = row[0]
                break
        if qid is not None:
            qid += 1
        else:
            qid = 1
        output = "<font size=3 color=red>Error in adding new question</font>"    
        db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        db_cursor = db_connection.cursor()
        student_sql_query = "INSERT INTO questions VALUES('"+str(qid)+"','"+question+"','"+optiona+"','"+optionb+"','"+optionc+"','"+optiond+"','"+correct+"')"
        db_cursor.execute(student_sql_query)
        db_connection.commit()
        print(db_cursor.rowcount, "Record Inserted")
        if db_cursor.rowcount == 1:
            output = "<font size=3 color=blue>New question added with question id = "+str(qid)+"</font>"
        context= {'data':output}
        return render(request, 'AddQuestion.html', context)           

def AddQuestion(request):
    if request.method == 'GET':
        return render(request,'AddQuestion.html', {})

def CandidateLogin(request):
    if request.method == 'GET':
        return render(request,'CandidateLogin.html', {})

def index(request):
    if request.method == 'GET':
        return render(request,'index.html', {})

def Register(request):
    if request.method == 'GET':
       return render(request, 'Register.html', {})
    
def AdminLogin(request):
    if request.method == 'GET':
       return render(request, 'AdminLogin.html', {})

def RegisterAction(request):
    if request.method == 'POST':
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        email = request.POST.get('t4', False)
        address = request.POST.get('t5', False)
        output = "none"
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username FROM register")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == username:
                    output = username+" Username already exists"
                    break                
        if output == "none":
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO register VALUES('"+username+"','"+password+"','"+contact+"','"+email+"','"+address+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            print(db_cursor.rowcount, "Record Inserted")
            if db_cursor.rowcount == 1:
                output = "<font size=3 color=blue>Signup process completed. Login to perform Evaluation</font>"
        context= {'data':output}
        return render(request, 'Register.html', context)

def CandidateLoginAction(request):
    if request.method == 'POST':
        global username
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        status = 'none'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'evaluation',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username,password FROM register")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == username and row[1] == password:
                    status = "success"        
        if status == 'success':
            output = 'Welcome '+username
            context= {'data':output}
            return render(request, "CandidateScreen.html", context)
        if status == 'none':
            context= {'data':'Invalid login details'}
            return render(request, 'CandidateLogin.html', context)
        
def AdminLoginAction(request):
    if request.method == 'POST':
        global username, contract, usersList
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        status = 'none'
        if username == 'admin' and password == 'admin':
            output = 'Welcome '+username
            context= {'data':output}
            return render(request, "AdminScreen.html", context)
        if status == 'none':
            context= {'data':'Invalid login details'}
            return render(request, 'AdminLogin.html', context)



        







        


        
