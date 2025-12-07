from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Tag(models.Model):
    """Tags for categorizing questions."""
    
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('questions:tag_questions', kwargs={'tag_name': self.name})
    
    def get_question_count(self):
        """Return the number of questions with this tag."""
        return self.questions.count()


class Question(models.Model):
    """Model for questions asked by users."""
    
    title = models.CharField(max_length=300)
    body = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='questions')
    tags = models.ManyToManyField(Tag, related_name='questions', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('questions:detail', kwargs={'pk': self.pk})
    
    @property
    def vote_count(self):
        """Calculate net votes for the question."""
        upvotes = self.votes.filter(vote_type=1).count()
        downvotes = self.votes.filter(vote_type=-1).count()
        return upvotes - downvotes
    
    @property
    def answer_count(self):
        return self.answers.count()
    
    @property
    def has_accepted_answer(self):
        return self.answers.filter(is_accepted=True).exists()
    
    def increment_views(self):
        self.views += 1
        self.save(update_fields=['views'])


class Answer(models.Model):
    """Model for answers to questions."""
    
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    body = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='answers')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_accepted = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-is_accepted', '-created_at']
    
    def __str__(self):
        return f"Answer to: {self.question.title[:50]}"
    
    @property
    def vote_count(self):
        """Calculate net votes for the answer."""
        upvotes = self.votes.filter(vote_type=1).count()
        downvotes = self.votes.filter(vote_type=-1).count()
        return upvotes - downvotes


class Vote(models.Model):
    """Model for votes on questions and answers."""
    
    UPVOTE = 1
    DOWNVOTE = -1
    VOTE_CHOICES = [
        (UPVOTE, 'Upvote'),
        (DOWNVOTE, 'Downvote'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes')
    question = models.ForeignKey(
        Question, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='votes'
    )
    answer = models.ForeignKey(
        Answer, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='votes'
    )
    vote_type = models.SmallIntegerField(choices=VOTE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'question'],
                name='unique_question_vote',
                condition=models.Q(question__isnull=False)
            ),
            models.UniqueConstraint(
                fields=['user', 'answer'],
                name='unique_answer_vote',
                condition=models.Q(answer__isnull=False)
            ),
        ]
    
    def __str__(self):
        target = self.question or self.answer
        return f"{self.user.username} voted on {target}"


class Comment(models.Model):
    """Model for comments on questions and answers."""
    
    body = models.TextField(max_length=600)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    question = models.ForeignKey(
        Question, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='comments'
    )
    answer = models.ForeignKey(
        Answer, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='comments'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Comment by {self.author.username}"

