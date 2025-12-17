from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserProfileViewSet, StudentViewSet, TeacherViewSet,
    StudentNetworkViewSet, TeacherNetworkViewSet,
    CategoryViewSet, SubCategoryViewSet, LanguageViewSet,
    CourseViewSet, ChapterViewSet, LessonViewSet,
    AssignmentViewSet, ExamViewSet, QuestionsViewSet, OptionViewSet,
    CertificateViewSet, ReviewViewSet, ReviewLikeViewSet
)

router = DefaultRouter()

router.register(r'user-profiles', UserProfileViewSet)
router.register(r'students', StudentViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'student-networks', StudentNetworkViewSet)
router.register(r'teacher-networks', TeacherNetworkViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'sub-categories', SubCategoryViewSet)
router.register(r'languages', LanguageViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'chapters', ChapterViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'assignments', AssignmentViewSet)
router.register(r'exams', ExamViewSet)
router.register(r'questions', QuestionsViewSet)
router.register(r'options', OptionViewSet)
router.register(r'certificates', CertificateViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'review-likes', ReviewLikeViewSet)


urlpatterns = [
    path('', include(router.urls)),
]
