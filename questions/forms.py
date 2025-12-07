from django import forms
from .models import Question, Answer, Comment, Tag


class QuestionForm(forms.ModelForm):
    """Form for creating and editing questions."""
    
    tags_input = forms.CharField(
        max_length=200,
        required=False,
        help_text='Enter tags separated by commas (e.g., python, django, web)',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'python, django, javascript'
        })
    )
    
    class Meta:
        model = Question
        fields = ['title', 'body']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'What is your question? Be specific.'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 12,
                'placeholder': 'Describe your problem in detail. Include code examples if applicable.'
            }),
        }
    
    def save(self, commit=True):
        question = super().save(commit=commit)
        if commit:
            # Handle tags
            tags_input = self.cleaned_data.get('tags_input', '')
            if tags_input:
                tag_names = [t.strip().lower() for t in tags_input.split(',') if t.strip()]
                question.tags.clear()
                for tag_name in tag_names:
                    tag, _ = Tag.objects.get_or_create(name=tag_name)
                    question.tags.add(tag)
        return question


class AnswerForm(forms.ModelForm):
    """Form for creating and editing answers."""
    
    class Meta:
        model = Answer
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Write your answer here. Be clear and provide examples if possible.'
            }),
        }
        labels = {
            'body': 'Your Answer'
        }


class CommentForm(forms.ModelForm):
    """Form for creating comments."""
    
    class Meta:
        model = Comment
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Add a comment...'
            }),
        }
        labels = {
            'body': ''
        }


class SearchForm(forms.Form):
    """Form for searching questions."""
    
    query = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search questions...'
        })
    )

