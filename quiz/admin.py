from django.contrib import admin
from .models import Category, Quizzes, Question, Answer

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']


@admin.register(Quizzes)
class QuizzesAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'data_created']
    list_filter = ['category']
    search_fields = ['title']

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4
    list_display = ['answer_text', 'is_right']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'difficulty', 'quiz', 'date_updated']
    list_filter = ['difficulty']
    search_fields = ['title']
    inlines = [AnswerInline]

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['id', 'answer_text', 'is_right', 'question', 'date_updated']
    list_filter = ['is_right']
    search_fields = ['answer_text']
