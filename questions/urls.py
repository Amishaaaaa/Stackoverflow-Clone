from django.urls import path
from . import views

app_name = 'questions'

urlpatterns = [
    # Question URLs
    path('', views.QuestionListView.as_view(), name='home'),
    path('question/<int:pk>/', views.QuestionDetailView.as_view(), name='detail'),
    path('question/ask/', views.QuestionCreateView.as_view(), name='ask'),
    path('question/<int:pk>/edit/', views.QuestionUpdateView.as_view(), name='edit'),
    path('question/<int:pk>/delete/', views.QuestionDeleteView.as_view(), name='delete'),
    
    # Answer URLs
    path('question/<int:pk>/answer/', views.add_answer, name='add_answer'),
    path('question/<int:question_pk>/answer/<int:answer_pk>/accept/', views.accept_answer, name='accept_answer'),
    
    # Vote and Comment URLs (AJAX)
    path('vote/', views.vote, name='vote'),
    path('comment/', views.add_comment, name='add_comment'),
    
    # Search
    path('search/', views.SearchView.as_view(), name='search'),
    
    # Tags
    path('tags/', views.TagListView.as_view(), name='tags'),
    path('tags/<str:tag_name>/', views.TagQuestionsView.as_view(), name='tag_questions'),
]

