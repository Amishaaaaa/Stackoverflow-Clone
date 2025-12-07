from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse
from django.http import JsonResponse
from django.db.models import Q, Count
from .models import Question, Answer, Vote, Comment, Tag
from .forms import QuestionForm, AnswerForm, CommentForm, SearchForm


class QuestionListView(ListView):
    """View for listing all questions."""
    
    model = Question
    template_name = 'questions/question_list.html'
    context_object_name = 'questions'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Question.objects.annotate(
            answers_count=Count('answers')
        ).select_related('author').prefetch_related('tags')
        
        # Sorting
        sort = self.request.GET.get('sort', 'newest')
        if sort == 'votes':
            queryset = sorted(queryset, key=lambda q: q.vote_count, reverse=True)
        elif sort == 'views':
            queryset = queryset.order_by('-views')
        elif sort == 'unanswered':
            queryset = queryset.filter(answers_count=0)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sort'] = self.request.GET.get('sort', 'newest')
        context['popular_tags'] = Tag.objects.annotate(
            q_count=Count('questions')
        ).order_by('-q_count')[:10]
        return context


class QuestionDetailView(DetailView):
    """View for displaying a single question with its answers."""
    
    model = Question
    template_name = 'questions/question_detail.html'
    context_object_name = 'question'
    
    def get_object(self):
        obj = super().get_object()
        obj.increment_views()
        return obj
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['answers'] = self.object.answers.select_related('author').all()
        context['answer_form'] = AnswerForm()
        context['comment_form'] = CommentForm()
        
        # Check if user has voted
        if self.request.user.is_authenticated:
            user_question_vote = Vote.objects.filter(
                user=self.request.user, 
                question=self.object
            ).first()
            context['user_question_vote'] = user_question_vote.vote_type if user_question_vote else 0
            
            # Get user votes on answers
            answer_votes = {}
            for vote in Vote.objects.filter(
                user=self.request.user, 
                answer__in=self.object.answers.all()
            ):
                answer_votes[vote.answer_id] = vote.vote_type
            context['answer_votes'] = answer_votes
        
        return context


class QuestionCreateView(LoginRequiredMixin, CreateView):
    """View for creating a new question."""
    
    model = Question
    form_class = QuestionForm
    template_name = 'questions/question_form.html'
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Your question has been posted!')
        return super().form_valid(form)


class QuestionUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """View for editing a question."""
    
    model = Question
    form_class = QuestionForm
    template_name = 'questions/question_form.html'
    
    def test_func(self):
        question = self.get_object()
        return self.request.user == question.author
    
    def get_initial(self):
        initial = super().get_initial()
        initial['tags_input'] = ', '.join([tag.name for tag in self.object.tags.all()])
        return initial
    
    def form_valid(self, form):
        messages.success(self.request, 'Your question has been updated!')
        return super().form_valid(form)


class QuestionDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """View for deleting a question."""
    
    model = Question
    template_name = 'questions/question_confirm_delete.html'
    success_url = reverse_lazy('questions:home')
    
    def test_func(self):
        question = self.get_object()
        return self.request.user == question.author
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Your question has been deleted!')
        return super().delete(request, *args, **kwargs)


@login_required
def add_answer(request, pk):
    """View for adding an answer to a question."""
    
    question = get_object_or_404(Question, pk=pk)
    
    if request.method == 'POST':
        form = AnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.question = question
            answer.author = request.user
            answer.save()
            
            # Award reputation to answerer
            request.user.profile.update_reputation(2)
            
            messages.success(request, 'Your answer has been posted!')
            return redirect('questions:detail', pk=question.pk)
    
    return redirect('questions:detail', pk=question.pk)


@login_required
def accept_answer(request, question_pk, answer_pk):
    """View for accepting an answer."""
    
    question = get_object_or_404(Question, pk=question_pk)
    answer = get_object_or_404(Answer, pk=answer_pk, question=question)
    
    if request.user != question.author:
        messages.error(request, 'Only the question author can accept an answer.')
        return redirect('questions:detail', pk=question_pk)
    
    # Unaccept any previously accepted answer
    question.answers.filter(is_accepted=True).update(is_accepted=False)
    
    # Accept the new answer
    answer.is_accepted = True
    answer.save()
    
    # Award reputation to answer author
    answer.author.profile.update_reputation(15)
    
    messages.success(request, 'Answer accepted!')
    return redirect('questions:detail', pk=question_pk)


@login_required
def vote(request):
    """AJAX view for voting on questions or answers."""
    
    if request.method == 'POST':
        vote_type = int(request.POST.get('vote_type'))
        question_id = request.POST.get('question_id')
        answer_id = request.POST.get('answer_id')
        
        if question_id:
            content_object = get_object_or_404(Question, pk=question_id)
            existing_vote = Vote.objects.filter(
                user=request.user, 
                question_id=question_id
            ).first()
        elif answer_id:
            content_object = get_object_or_404(Answer, pk=answer_id)
            existing_vote = Vote.objects.filter(
                user=request.user, 
                answer_id=answer_id
            ).first()
        else:
            return JsonResponse({'error': 'Invalid request'}, status=400)
        
        # Prevent self-voting
        if content_object.author == request.user:
            return JsonResponse({'error': 'You cannot vote on your own content'}, status=400)
        
        if existing_vote:
            if existing_vote.vote_type == vote_type:
                # Remove vote if clicking same button
                existing_vote.delete()
                new_vote_type = 0
            else:
                # Change vote
                existing_vote.vote_type = vote_type
                existing_vote.save()
                new_vote_type = vote_type
        else:
            # Create new vote
            vote_data = {
                'user': request.user,
                'vote_type': vote_type
            }
            if question_id:
                vote_data['question_id'] = question_id
            else:
                vote_data['answer_id'] = answer_id
            
            Vote.objects.create(**vote_data)
            new_vote_type = vote_type
            
            # Update reputation
            reputation_change = 10 if vote_type == 1 else -2
            content_object.author.profile.update_reputation(reputation_change)
        
        return JsonResponse({
            'vote_count': content_object.vote_count,
            'user_vote': new_vote_type
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def add_comment(request):
    """AJAX view for adding comments."""
    
    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        answer_id = request.POST.get('answer_id')
        body = request.POST.get('body')
        
        if not body:
            return JsonResponse({'error': 'Comment cannot be empty'}, status=400)
        
        comment = Comment(body=body, author=request.user)
        
        if question_id:
            comment.question_id = question_id
        elif answer_id:
            comment.answer_id = answer_id
        else:
            return JsonResponse({'error': 'Invalid request'}, status=400)
        
        comment.save()
        
        return JsonResponse({
            'success': True,
            'comment_id': comment.id,
            'author': comment.author.username,
            'body': comment.body,
            'created_at': comment.created_at.strftime('%b %d, %Y at %H:%M')
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


class SearchView(ListView):
    """View for searching questions."""
    
    model = Question
    template_name = 'questions/search_results.html'
    context_object_name = 'questions'
    paginate_by = 10
    
    def get_queryset(self):
        query = self.request.GET.get('q', '')
        if query:
            return Question.objects.filter(
                Q(title__icontains=query) | 
                Q(body__icontains=query) |
                Q(tags__name__icontains=query)
            ).distinct().select_related('author').prefetch_related('tags')
        return Question.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context


class TagQuestionsView(ListView):
    """View for listing questions by tag."""
    
    model = Question
    template_name = 'questions/tag_questions.html'
    context_object_name = 'questions'
    paginate_by = 10
    
    def get_queryset(self):
        self.tag = get_object_or_404(Tag, name=self.kwargs['tag_name'])
        return Question.objects.filter(tags=self.tag).select_related('author').prefetch_related('tags')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag'] = self.tag
        return context


class TagListView(ListView):
    """View for listing all tags."""
    
    model = Tag
    template_name = 'questions/tag_list.html'
    context_object_name = 'tags'
    
    def get_queryset(self):
        return Tag.objects.annotate(
            question_count=Count('questions')
        ).order_by('-question_count')

