from .models import Task
from modeltranslation.translator import TranslationOptions, register

@register(Task)
class TaskTranslationOptions(TranslationOptions):
    fields = ("title", "history_theme", "my_favorite_theme",)
