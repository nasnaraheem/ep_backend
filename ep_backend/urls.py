"""
URL configuration for ExamPilot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import TrainerSignUpView
from accounts.views import StudentSignUpView
from accounts.views import StudentProfileRetrieveUpdateDeletView
from rest_framework.authtoken.views import ObtainAuthToken
from accounts.views import TrainerProfileRetrieveUpdateView
from assessment.views import AssessmentListCreateView
from assessment.views import AssessmentRetriveUpdateDeleteView
from questions.views import QuestionsCreateView
from questions.views import QuestionRetrieveUpdateDeleteView
from submission.views import SubmissionListCreateView
from submission.views import SubmitSubmissionView
from answer.views import AnswerCreateView
from answer.views import AnswerEvaluationView


urlpatterns = [
    path('admin/', admin.site.urls),
    path("trainer/signup/",TrainerSignUpView.as_view()),
    path("token/",ObtainAuthToken.as_view()),
    path("trainer/profile/",TrainerProfileRetrieveUpdateView.as_view()),
    #student
     path("student/signup/",StudentSignUpView.as_view()),
      path("student/profile/",StudentProfileRetrieveUpdateDeletView.as_view()),

    #assessment

    path("assesment/",AssessmentListCreateView.as_view()),
    path("assesment/<int:pk>/",AssessmentRetriveUpdateDeleteView.as_view()),

    #questions
    path("assesment/<int:pk>/questions/",QuestionsCreateView.as_view()),
    path("questions/<int:pk>/",QuestionRetrieveUpdateDeleteView.as_view()),

    #submission
    path("assesment/<int:pk>/submission/",SubmissionListCreateView.as_view()),
    path("submission/<int:pk>/submit/",SubmitSubmissionView.as_view()),

    #answer
    path("submission/<int:submission_id>/questions/<int:question_id>/answers/",AnswerCreateView.as_view()),
    path("answer/<int:pk>/evaluate/",AnswerEvaluationView.as_view()),
   
   




]
