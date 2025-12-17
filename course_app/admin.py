from django.contrib import admin
from .models import (UserProfile,Student,Teacher,StudentNetwork,TeacherNetwork,Category,SubCategory,
                     Language,Course,Chapter,Lesson,Assignment,Exam,Questions,Option,Certificate,Review,ReviewLike)
from modeltranslation.admin import TranslationAdmin

@admin.register(StudentNetwork)
class StudentNetworkAdmin(TranslationAdmin):
    list_display = ("network_name",)

@admin.register(TeacherNetwork)
class TeacherNetworkAdmin(TranslationAdmin):
    list_display = ("network_name",)

@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    list_display = ("category_name",)

@admin.register(SubCategory)
class SubCategoryAdmin(TranslationAdmin):
    list_display = ("subcategory_name",)

@admin.register(Language)
class LanguageAdmin(TranslationAdmin):
    list_display = ("language_name",)

@admin.register(Course)
class CourseAdmin(TranslationAdmin):
    list_display = ("course_name",)

@admin.register(Chapter)
class ChapterAdmin(TranslationAdmin):
    list_display = ("chapter_name",)

@admin.register(Lesson)
class LessonAdmin(TranslationAdmin):
    list_display = ("lesson_name",)

@admin.register(Assignment)
class AssignmentAdmin(TranslationAdmin):
    list_display = ("title",)

@admin.register(Exam)
class ExamAdmin(TranslationAdmin):
    list_display = ("exam_name",)

@admin.register(Questions)
class QuestionsAdmin(TranslationAdmin):
    list_display = ("questions_name",)

@admin.register(Option)
class OptionAdmin(TranslationAdmin):
    list_display = ("option_name",)

admin.site.register(UserProfile)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Certificate)
admin.site.register(Review)
admin.site.register(ReviewLike)
