from django.urls import path
from . import views


urlpatterns = [
    path('quizzes/', views.Quiz.as_view(), name='quizzes'),
    path('quizzes/<str:topic>/', views.RandomQuestion.as_view(), name='random-question'),
    path('quizzes/<str:topic>/all/', views.QuizQuestion.as_view(), name='quiz-questions'),
]