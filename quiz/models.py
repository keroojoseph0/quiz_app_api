from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Category(models.Model):

    class Meta:
        verbose_name_plural = _("Categories")
        verbose_name = _("Category")
        ordering = ['name']


    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Quizzes(models.Model):

    class Meta:
        verbose_name_plural = _("Quizzes")
        verbose_name = _("Quiz")
        ordering = ['id']

    title = models.CharField(
        max_length=100, 
        default=_("New Quiz"), 
        verbose_name=_("Quiz Title")
        )
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING)
    data_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Updated(models.Model):

    class Meta:
        abstract = True

    date_updated = models.DateTimeField(auto_now=True, verbose_name=_("Last Updated"))


class Question(Updated):
    
    class Meta:
        verbose_name_plural = _("Questions")
        verbose_name = _("Question")
        ordering = ['id']

    SCALE = (
        (0, _("Fundamental")),
        (1, _("Beginner")),
        (2, _("Intermediate")),
        (3, _("Advanced")),
        (4, _("Expert"))
    )

    TYPE = (
        (0, _("Multiple Choice")),
    )

    quiz = models.ForeignKey(Quizzes, on_delete=models.DO_NOTHING, related_name="questions")
    technique = models.IntegerField(choices=TYPE, default=0, verbose_name=_("Type of Question"))
    difficulty = models.IntegerField(choices=SCALE, default=0, verbose_name=_("Difficulty Level"))
    title = models.CharField(max_length=100, verbose_name=_("Question Title"))
    data_created = models.DateTimeField(auto_now_add=True, verbose_name=_("Date Created"))
    is_active = models.BooleanField(default=False, verbose_name=_("Is Active"))
    def __str__(self):
        
        return self.title

class Answer(Updated):

    class Meta:
        verbose_name_plural = _("Answers")
        verbose_name = _("Answer")
        ordering = ['id']

    question = models.ForeignKey(Question, on_delete=models.DO_NOTHING, related_name="answers")
    answer_text = models.CharField(max_length=100, verbose_name=_("Answer Text"))
    is_right = models.BooleanField(default=False, verbose_name=_("Is Correct Answer"))

    def __str__(self):
        return self.answer_text