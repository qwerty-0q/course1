from .models import (StudentNetwork,TeacherNetwork ,Category,SubCategory,Language,Course,
                     Chapter,Lesson,Assignment,Exam,Questions,Option)
from modeltranslation.translator import TranslationOptions,register

@register(StudentNetwork)
class StudentNetworkTranslationOptions(TranslationOptions):
    fields = ('network_name',)

@register(TeacherNetwork)
class TeacherNetworkTranslationOptions(TranslationOptions):
    fields = ('network_name',)

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name',)

@register(Language)
class LanguageTranslationOptions(TranslationOptions):
    fields = ('language_name',)

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name','description')

@register(Chapter)
class ChapterTranslationOptions(TranslationOptions):
    fields = ('chapter_name',)

@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('lesson_name',)

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('exam_name',)

@register(Questions)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('questions_name',)

@register(Option)
class OptionTranslationOptions(TranslationOptions):
    fields = ('option_name',)


