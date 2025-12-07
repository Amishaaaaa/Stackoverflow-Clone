# StackOverflow Clone - Project Documentation

> A full-featured Question & Answer platform built with Django, inspired by StackOverflow

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Features](#features)
4. [Technology Stack](#technology-stack)
5. [Project Structure](#project-structure)
6. [Database Models](#database-models)
7. [URL Routes](#url-routes)
8. [Views & Controllers](#views--controllers)
9. [Templates](#templates)
10. [Static Files](#static-files)
11. [Authentication System](#authentication-system)
12. [Voting System](#voting-system)
13. [Reputation System](#reputation-system)
14. [Search Functionality](#search-functionality)
15. [Installation Guide](#installation-guide)
16. [Configuration](#configuration)
17. [API Reference](#api-reference)
18. [Future Enhancements](#future-enhancements)

---

## 🎯 Project Overview

This StackOverflow Clone is a community-driven Q&A platform where developers can:
- Ask programming questions
- Provide answers to help others
- Vote on the best content
- Build reputation through contributions
- Organize content with tags

### Purpose
The project demonstrates a complete Django web application with:
- User authentication and authorization
- CRUD operations
- AJAX-powered interactions
- Responsive modern UI
- Database relationships
- Form handling and validation

---

## 🏗️ Architecture

### MVC Pattern (MTV in Django)
```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT                                │
│                    (Web Browser)                             │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP Request
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                      URL Router                              │
│                    (urls.py)                                 │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                        VIEWS                                 │
│                    (views.py)                                │
│           - Process request                                  │
│           - Business logic                                   │
│           - Return response                                  │
└────────────┬────────────────────────────────┬───────────────┘
             │                                │
             ▼                                ▼
┌────────────────────────┐      ┌────────────────────────────┐
│        MODELS          │      │        TEMPLATES           │
│      (models.py)       │      │       (*.html)             │
│   - Database schema    │      │   - HTML structure         │
│   - Data validation    │      │   - Django template tags   │
│   - Business rules     │      │   - Dynamic content        │
└────────────┬───────────┘      └────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATABASE                                │
│                     (SQLite)                                 │
└─────────────────────────────────────────────────────────────┘
```

### Application Structure
```
┌─────────────────────────────────────────────────────────────┐
│                    stackoverflow_clone                       │
│                    (Main Project)                            │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  accounts   │  │  questions  │  │  templates/static   │  │
│  │             │  │             │  │                     │  │
│  │ - User Auth │  │ - Q&A CRUD  │  │ - HTML Templates    │  │
│  │ - Profiles  │  │ - Voting    │  │ - CSS Styles        │  │
│  │ - Register  │  │ - Comments  │  │ - JavaScript        │  │
│  │ - Login     │  │ - Tags      │  │                     │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## ✨ Features

### Core Features

| Feature | Description |
|---------|-------------|
| **User Registration** | Create new accounts with email verification |
| **Authentication** | Secure login/logout with session management |
| **User Profiles** | Customizable profiles with bio, location, avatar |
| **Ask Questions** | Post questions with rich text and tags |
| **Answer Questions** | Provide solutions to community questions |
| **Voting System** | Upvote/downvote questions and answers |
| **Accept Answers** | Question authors can mark best answers |
| **Comments** | Add clarifying comments to Q&A |
| **Tags** | Categorize questions with multiple tags |
| **Search** | Full-text search across questions |
| **Reputation** | Gamification through reputation points |

### User Experience Features

| Feature | Description |
|---------|-------------|
| **Responsive Design** | Works on desktop, tablet, and mobile |
| **Dark Theme** | Modern dark UI with orange accents |
| **AJAX Voting** | Vote without page reload |
| **Real-time Feedback** | Toast notifications for actions |
| **Keyboard Shortcuts** | Press "/" to focus search |
| **Pagination** | Navigate through large result sets |

---

## 🛠️ Technology Stack

### Backend
| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Programming language |
| **Django 4.2+** | Web framework |
| **SQLite** | Database (development) |
| **Django ORM** | Database abstraction |

### Frontend
| Technology | Purpose |
|------------|---------|
| **HTML5** | Page structure |
| **CSS3** | Styling and animations |
| **JavaScript (ES6+)** | Client-side interactivity |
| **Bootstrap 5** | UI component framework |
| **Bootstrap Icons** | Icon library |

### Third-Party Packages
| Package | Purpose |
|---------|---------|
| **django-crispy-forms** | Beautiful form rendering |
| **crispy-bootstrap5** | Bootstrap 5 template pack |
| **Pillow** | Image processing for avatars |

---

## 📁 Project Structure

```
Stack overflow clone/
│
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                 # Project readme
├── DOCUMENTATION.md          # This file
├── .gitignore               # Git ignore rules
│
├── stackoverflow_clone/      # Main project configuration
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py              # WSGI entry point
│   └── asgi.py              # ASGI entry point
│
├── accounts/                 # User authentication app
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── forms.py             # User forms
│   ├── models.py            # Profile model
│   ├── signals.py           # Auto-create profiles
│   ├── urls.py              # Account URLs
│   └── views.py             # Auth views
│
├── questions/                # Core Q&A app
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── forms.py             # Q&A forms
│   ├── models.py            # Q&A models
│   ├── urls.py              # Q&A URLs
│   ├── views.py             # Q&A views
│   └── management/
│       └── commands/
│           └── populate_data.py  # Sample data command
│
├── templates/                # HTML templates
│   ├── base.html            # Base template
│   ├── accounts/            # Auth templates
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   └── profile_edit.html
│   └── questions/           # Q&A templates
│       ├── question_list.html
│       ├── question_detail.html
│       ├── question_form.html
│       ├── question_confirm_delete.html
│       ├── search_results.html
│       ├── tag_list.html
│       └── tag_questions.html
│
├── static/                   # Static assets
│   ├── css/
│   │   └── style.css        # Custom styles
│   └── js/
│       └── main.js          # Custom JavaScript
│
└── media/                    # User uploads
    └── avatars/             # Profile pictures
```

---

## 🗄️ Database Models

### Entity Relationship Diagram

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│     User     │       │   Profile    │       │   Question   │
├──────────────┤       ├──────────────┤       ├──────────────┤
│ id (PK)      │──1:1──│ user (FK)    │       │ id (PK)      │
│ username     │       │ bio          │       │ title        │
│ email        │       │ location     │   ┌───│ author (FK)  │
│ password     │       │ website      │   │   │ body         │
│ first_name   │       │ avatar       │   │   │ created_at   │
│ last_name    │       │ reputation   │   │   │ updated_at   │
└──────────────┘       │ created_at   │   │   │ views        │
       │               └──────────────┘   │   └──────────────┘
       │                                  │          │
       │ 1:N                              │          │ M:N
       │                                  │          │
       ▼                                  │          ▼
┌──────────────┐                          │   ┌──────────────┐
│    Answer    │                          │   │     Tag      │
├──────────────┤                          │   ├──────────────┤
│ id (PK)      │                          │   │ id (PK)      │
│ question(FK) │──────────────────────────┘   │ name         │
│ author (FK)  │                              │ description  │
│ body         │                              │ created_at   │
│ is_accepted  │                              └──────────────┘
│ created_at   │
│ updated_at   │
└──────────────┘
       │
       │ 1:N
       ▼
┌──────────────┐       ┌──────────────┐
│    Vote      │       │   Comment    │
├──────────────┤       ├──────────────┤
│ id (PK)      │       │ id (PK)      │
│ user (FK)    │       │ author (FK)  │
│ question(FK) │       │ question(FK) │
│ answer (FK)  │       │ answer (FK)  │
│ vote_type    │       │ body         │
│ created_at   │       │ created_at   │
└──────────────┘       └──────────────┘
```

### Model Details

#### User (Django Built-in)
```python
# Fields: id, username, email, password, first_name, last_name
# Extended by Profile model via OneToOneField
```

#### Profile
```python
class Profile(models.Model):
    user = models.OneToOneField(User)  # Link to User
    bio = models.TextField()            # User biography
    location = models.CharField()       # User location
    website = models.URLField()         # Personal website
    avatar = models.ImageField()        # Profile picture
    reputation = models.IntegerField()  # Reputation points
    created_at = models.DateTimeField() # Join date
```

#### Question
```python
class Question(models.Model):
    title = models.CharField()          # Question title
    body = models.TextField()           # Question content
    author = models.ForeignKey(User)    # Who asked
    tags = models.ManyToManyField(Tag)  # Categories
    created_at = models.DateTimeField() # When asked
    updated_at = models.DateTimeField() # Last edit
    views = models.PositiveIntegerField() # View count
```

#### Answer
```python
class Answer(models.Model):
    question = models.ForeignKey(Question)  # Parent question
    body = models.TextField()               # Answer content
    author = models.ForeignKey(User)        # Who answered
    is_accepted = models.BooleanField()     # Best answer?
    created_at = models.DateTimeField()     # When answered
    updated_at = models.DateTimeField()     # Last edit
```

#### Vote
```python
class Vote(models.Model):
    UPVOTE = 1
    DOWNVOTE = -1
    
    user = models.ForeignKey(User)       # Who voted
    question = models.ForeignKey(Question)  # Voted question
    answer = models.ForeignKey(Answer)   # Voted answer
    vote_type = models.SmallIntegerField()  # +1 or -1
    created_at = models.DateTimeField()  # When voted
```

#### Tag
```python
class Tag(models.Model):
    name = models.CharField()           # Tag name (unique)
    description = models.TextField()    # Tag description
    created_at = models.DateTimeField() # Creation date
```

#### Comment
```python
class Comment(models.Model):
    body = models.TextField()            # Comment text
    author = models.ForeignKey(User)     # Who commented
    question = models.ForeignKey(Question)  # On question
    answer = models.ForeignKey(Answer)   # On answer
    created_at = models.DateTimeField()  # When commented
```

---

## 🔗 URL Routes

### Main URLs (`stackoverflow_clone/urls.py`)
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('questions.urls')),
    path('accounts/', include('accounts.urls')),
]
```

### Questions URLs (`questions/urls.py`)
| URL Pattern | View | Name | Description |
|-------------|------|------|-------------|
| `/` | QuestionListView | home | Homepage with all questions |
| `/question/<id>/` | QuestionDetailView | detail | Single question page |
| `/question/ask/` | QuestionCreateView | ask | Ask new question |
| `/question/<id>/edit/` | QuestionUpdateView | edit | Edit question |
| `/question/<id>/delete/` | QuestionDeleteView | delete | Delete question |
| `/question/<id>/answer/` | add_answer | add_answer | Post answer |
| `/question/<q_id>/answer/<a_id>/accept/` | accept_answer | accept_answer | Accept answer |
| `/vote/` | vote | vote | AJAX voting |
| `/comment/` | add_comment | add_comment | AJAX comment |
| `/search/` | SearchView | search | Search questions |
| `/tags/` | TagListView | tags | All tags |
| `/tags/<name>/` | TagQuestionsView | tag_questions | Questions by tag |

### Accounts URLs (`accounts/urls.py`)
| URL Pattern | View | Name | Description |
|-------------|------|------|-------------|
| `/accounts/register/` | RegisterView | register | User registration |
| `/accounts/login/` | CustomLoginView | login | User login |
| `/accounts/logout/` | CustomLogoutView | logout | User logout |
| `/accounts/profile/<username>/` | ProfileView | profile | User profile |
| `/accounts/profile/edit/` | profile_edit | profile_edit | Edit profile |

---

## 👁️ Views & Controllers

### Class-Based Views (CBV)

#### QuestionListView
```python
class QuestionListView(ListView):
    """
    Homepage displaying all questions.
    
    Features:
    - Pagination (10 per page)
    - Sorting (newest, votes, views, unanswered)
    - Popular tags sidebar
    """
    model = Question
    template_name = 'questions/question_list.html'
    paginate_by = 10
```

#### QuestionDetailView
```python
class QuestionDetailView(DetailView):
    """
    Single question page with answers.
    
    Features:
    - Auto-increment view count
    - Display all answers
    - Show voting controls
    - Comment forms
    """
    model = Question
    template_name = 'questions/question_detail.html'
```

#### QuestionCreateView
```python
class QuestionCreateView(LoginRequiredMixin, CreateView):
    """
    Form to ask a new question.
    
    Features:
    - Login required
    - Auto-set author
    - Tag parsing
    """
    model = Question
    form_class = QuestionForm
```

### Function-Based Views (FBV)

#### vote (AJAX)
```python
@login_required
def vote(request):
    """
    Handle voting via AJAX.
    
    POST Parameters:
    - vote_type: 1 (upvote) or -1 (downvote)
    - question_id or answer_id
    
    Returns: JSON with new vote count
    """
```

#### add_comment (AJAX)
```python
@login_required
def add_comment(request):
    """
    Add comment via AJAX.
    
    POST Parameters:
    - body: Comment text
    - question_id or answer_id
    
    Returns: JSON with comment data
    """
```

---

## 🎨 Templates

### Template Inheritance
```
base.html
├── questions/question_list.html
├── questions/question_detail.html
├── questions/question_form.html
├── questions/question_confirm_delete.html
├── questions/search_results.html
├── questions/tag_list.html
├── questions/tag_questions.html
├── accounts/login.html
├── accounts/register.html
├── accounts/profile.html
└── accounts/profile_edit.html
```

### Base Template Structure
```html
<!DOCTYPE html>
<html>
<head>
    <!-- Meta tags, CSS links -->
</head>
<body>
    <!-- Navigation -->
    <nav>{% block nav %}{% endblock %}</nav>
    
    <!-- Messages -->
    {% if messages %}...{% endif %}
    
    <!-- Main Content -->
    <main>{% block content %}{% endblock %}</main>
    
    <!-- Footer -->
    <footer>...</footer>
    
    <!-- JavaScript -->
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### Template Tags Used
| Tag | Purpose |
|-----|---------|
| `{% extends %}` | Template inheritance |
| `{% block %}` | Define overridable sections |
| `{% include %}` | Include partial templates |
| `{% url %}` | Generate URLs |
| `{% csrf_token %}` | CSRF protection |
| `{% for %}` | Loop iteration |
| `{% if %}` | Conditional rendering |
| `{% load %}` | Load template libraries |
| `{{ variable }}` | Output variables |
| `{{ var\|filter }}` | Apply filters |

---

## 📁 Static Files

### CSS Architecture (`static/css/style.css`)

```css
/* CSS Variables for theming */
:root {
    --primary: #f48225;      /* Orange accent */
    --secondary: #0a95ff;    /* Blue links */
    --bg-dark: #0d1117;      /* Dark background */
    --bg-card: #161b22;      /* Card background */
    --text-primary: #e6edf3; /* Main text */
    --text-secondary: #8b949e; /* Muted text */
}

/* Component Classes */
.question-card { }    /* Question list items */
.vote-controls { }    /* Voting buttons */
.tag { }              /* Tag badges */
.auth-card { }        /* Login/Register forms */
.profile-card { }     /* User profile */
```

### JavaScript (`static/js/main.js`)

```javascript
// Main modules
initVoting();    // AJAX voting
initComments();  // AJAX comments
initSearch();    // Search shortcuts
initTooltips();  // Bootstrap tooltips

// Utility functions
getCSRFToken();      // Get CSRF token
showToast();         // Notification toasts
confirmAction();     // Confirmation dialogs
```

---

## 🔐 Authentication System

### Registration Flow
```
1. User visits /accounts/register/
2. Fills out form (username, email, password)
3. Form validation
4. User created in database
5. Signal creates Profile automatically
6. Redirect to login page
```

### Login Flow
```
1. User visits /accounts/login/
2. Enters credentials
3. Django authenticates
4. Session created
5. Redirect to homepage
```

### Profile Signal
```python
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Auto-create Profile when User is created."""
    if created:
        Profile.objects.create(user=instance)
```

### Authorization
| Decorator/Mixin | Purpose |
|-----------------|---------|
| `@login_required` | Require authentication |
| `LoginRequiredMixin` | CBV authentication |
| `UserPassesTestMixin` | Custom authorization |

---

## 👍 Voting System

### How Voting Works
```
1. User clicks upvote/downvote button
2. JavaScript sends AJAX POST to /vote/
3. Server validates:
   - User is authenticated
   - User is not voting on own content
   - Check for existing vote
4. Create/update/delete vote
5. Return new vote count as JSON
6. JavaScript updates UI
```

### Vote Logic
```python
if existing_vote:
    if same_vote_type:
        delete_vote()      # Toggle off
    else:
        change_vote()      # Switch vote
else:
    create_vote()          # New vote
```

### Reputation Changes
| Action | Points |
|--------|--------|
| Your question/answer upvoted | +10 |
| Your question/answer downvoted | -2 |
| Your answer accepted | +15 |
| You post an answer | +2 |

---

## 🏆 Reputation System

### Earning Reputation
```python
# When receiving upvote
profile.update_reputation(10)

# When receiving downvote
profile.update_reputation(-2)

# When answer is accepted
profile.update_reputation(15)

# When posting an answer
profile.update_reputation(2)
```

### Reputation Display
- Shown next to username
- Displayed on profile page
- Used for sorting users

---

## 🔍 Search Functionality

### Search Implementation
```python
class SearchView(ListView):
    def get_queryset(self):
        query = self.request.GET.get('q', '')
        return Question.objects.filter(
            Q(title__icontains=query) |      # Search title
            Q(body__icontains=query) |       # Search body
            Q(tags__name__icontains=query)   # Search tags
        ).distinct()
```

### Search Features
- Full-text search across questions
- Searches in titles, bodies, and tags
- Case-insensitive matching
- Pagination of results

---

## 📦 Installation Guide

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git (optional)

### Step-by-Step Installation

```bash
# 1. Navigate to project directory
cd "Stack overflow clone"

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run database migrations
python manage.py makemigrations
python manage.py migrate

# 6. Create superuser (optional)
python manage.py createsuperuser

# 7. Load sample data (optional)
python manage.py populate_data

# 8. Run development server
python manage.py runserver

# 9. Open browser to http://127.0.0.1:8000
```

---

## ⚙️ Configuration

### Key Settings (`settings.py`)

```python
# Security
SECRET_KEY = 'your-secret-key'  # Change in production!
DEBUG = True                     # Set False in production

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Static files
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Authentication
LOGIN_REDIRECT_URL = 'questions:home'
LOGOUT_REDIRECT_URL = 'questions:home'
LOGIN_URL = 'accounts:login'

# Crispy Forms
CRISPY_TEMPLATE_PACK = 'bootstrap5'
```

### Environment Variables (Production)
```bash
export SECRET_KEY='your-production-secret-key'
export DEBUG=False
export ALLOWED_HOSTS='yourdomain.com'
export DATABASE_URL='postgres://...'
```

---

## 📡 API Reference

### AJAX Endpoints

#### Vote
```
POST /vote/

Request:
{
    "vote_type": 1 or -1,
    "question_id": <int> or "answer_id": <int>
}

Response:
{
    "vote_count": <int>,
    "user_vote": <int>
}

Errors:
{
    "error": "You cannot vote on your own content"
}
```

#### Add Comment
```
POST /comment/

Request:
{
    "body": "<string>",
    "question_id": <int> or "answer_id": <int>
}

Response:
{
    "success": true,
    "comment_id": <int>,
    "author": "<string>",
    "body": "<string>",
    "created_at": "<string>"
}
```

---

## 🚀 Future Enhancements

### Planned Features
- [ ] Markdown support for questions/answers
- [ ] Email notifications
- [ ] User badges/achievements
- [ ] Bookmarking questions
- [ ] Rich text editor (WYSIWYG)
- [ ] Image uploads in posts
- [ ] User activity timeline
- [ ] Related questions suggestions
- [ ] API with Django REST Framework
- [ ] Real-time notifications with WebSockets
- [ ] OAuth login (Google, GitHub)
- [ ] Dark/Light theme toggle
- [ ] Multi-language support
- [ ] Spam detection
- [ ] Moderation tools

### Production Considerations
- [ ] PostgreSQL database
- [ ] Redis caching
- [ ] Celery for background tasks
- [ ] AWS S3 for media storage
- [ ] HTTPS/SSL certificates
- [ ] Rate limiting
- [ ] Error monitoring (Sentry)
- [ ] Performance monitoring

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgements

- Inspired by [Stack Overflow](https://stackoverflow.com/)
- Built with [Django](https://www.djangoproject.com/)
- Styled with [Bootstrap 5](https://getbootstrap.com/)
- Icons from [Bootstrap Icons](https://icons.getbootstrap.com/)
- Fonts from [Google Fonts](https://fonts.google.com/)

---

**Built with ❤️ using Django**

