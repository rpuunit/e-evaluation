from django.urls import path

from . import views

urlpatterns = [path("index.html", views.index, name="index"),
	       path('AdminLogin.html', views.AdminLogin, name="AdminLogin"), 
	       path('CandidateLogin.html', views.CandidateLogin, name="CandidateLogin"), 
	       path('Register.html', views.Register, name="Register"),
	       path('RegisterAction', views.RegisterAction, name="RegisterAction"),	
	       path('CandidateLoginAction', views.CandidateLoginAction, name="CandidateLoginAction"),
	       path('AdminLoginAction', views.AdminLoginAction, name="AdminLoginAction"),
	       path('ViewQuestions', views.ViewQuestions, name="ViewQuestions"),
	       path('ViewMarks', views.ViewMarks, name="ViewMarks"),
	       path('AddQuestion', views.AddQuestion, name="AddQuestion"),
	       path('AddQuestionAction', views.AddQuestionAction, name="AddQuestionAction"),
	       path('WriteExam', views.WriteExam, name="WriteExam"), 
	       path('WriteExamAction', views.WriteExamAction, name="WriteExamAction"), 	
	       path('ViewStudentMarks', views.ViewStudentMarks, name="ViewStudentMarks"),		       
]
