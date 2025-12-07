from django.contrib import admin
from .models import Question, Answer, Vote, Comment, Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_question_count', 'created_at']
    search_fields = ['name']
    readonly_fields = ['created_at']
    
    def get_question_count(self, obj):
        return obj.questions.count()
    get_question_count.short_description = 'Questions'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'vote_count', 'answer_count', 'views', 'created_at']
    list_filter = ['created_at', 'tags']
    search_fields = ['title', 'body', 'author__username']
    readonly_fields = ['views', 'created_at', 'updated_at']
    filter_horizontal = ['tags']


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'author', 'vote_count', 'is_accepted', 'created_at']
    list_filter = ['is_accepted', 'created_at']
    search_fields = ['body', 'author__username', 'question__title']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'vote_type', 'question', 'answer', 'created_at']
    list_filter = ['vote_type', 'created_at']
    search_fields = ['user__username']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'author', 'question', 'answer', 'created_at']
    list_filter = ['created_at']
    search_fields = ['body', 'author__username']

