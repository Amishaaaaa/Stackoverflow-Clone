# StackOverflow Clone

A full-featured Q&A platform built with Django, inspired by StackOverflow.

![Django](https://img.shields.io/badge/Django-4.2+-green.svg)
![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

### 🔐 User Authentication
- User registration and login
- User profiles with reputation system
- Profile customization (bio, location, website, avatar)

### ❓ Questions
- Ask questions with rich text
- Edit and delete your questions
- Tag questions for better categorization
- View count tracking
- Sort by newest, most voted, most viewed, or unanswered

### 💬 Answers
- Post answers to questions
- Accept best answer (question author only)
- Edit and delete your answers

### 👍 Voting System
- Upvote/downvote questions and answers
- Reputation system based on votes
- Vote indicators showing user's vote

### 💭 Comments
- Add comments to questions and answers
- AJAX-powered comment submission

### 🏷️ Tags
- Tag questions with multiple tags
- Browse questions by tag
- View all available tags

### 🔍 Search
- Full-text search across questions
- Search in titles, bodies, and tags

## Tech Stack

- **Backend:** Django 4.2+
- **Database:** SQLite (development) / PostgreSQL (production)
- **Frontend:** HTML5, CSS3, JavaScript
- **CSS Framework:** Bootstrap 5
- **Icons:** Bootstrap Icons
- **Fonts:** Source Sans 3 (Google Fonts)

## Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository**
   ```bash
   cd "Stack overflow clone"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open your browser**
   Navigate to `http://127.0.0.1:8000`

## Project Structure

```
stackoverflow_clone/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── stackoverflow_clone/          # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/                     # User authentication app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
│
├── questions/                    # Core Q&A app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/                    # HTML templates
│   ├── base.html
│   ├── accounts/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   └── profile_edit.html
│   └── questions/
│       ├── question_list.html
│       ├── question_detail.html
│       ├── question_form.html
│       ├── question_confirm_delete.html
│       ├── search_results.html
│       ├── tag_list.html
│       └── tag_questions.html
│
└── static/                       # Static files
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## Usage

### For Users

1. **Register** - Create a new account
2. **Login** - Access your account
3. **Ask Questions** - Post questions with tags
4. **Answer Questions** - Help others by answering
5. **Vote** - Upvote/downvote helpful content
6. **Accept Answers** - Mark the best answer for your questions
7. **Comment** - Add clarifying comments
8. **Build Reputation** - Earn points through contributions

### For Admins

Access the admin panel at `/admin/` to:
- Manage users
- Moderate questions and answers
- Manage tags
- View statistics

## Reputation System

| Action | Points |
|--------|--------|
| Answer posted | +2 |
| Answer accepted | +15 |
| Question/Answer upvoted | +10 |
| Question/Answer downvoted | -2 |

## API Endpoints

### Questions
- `GET /` - List all questions
- `GET /question/<id>/` - Question detail
- `POST /question/ask/` - Create question
- `POST /question/<id>/edit/` - Edit question
- `POST /question/<id>/delete/` - Delete question

### Answers
- `POST /question/<id>/answer/` - Post answer
- `POST /question/<q_id>/answer/<a_id>/accept/` - Accept answer

### Voting & Comments (AJAX)
- `POST /vote/` - Vote on question/answer
- `POST /comment/` - Add comment

### Tags
- `GET /tags/` - List all tags
- `GET /tags/<tag_name>/` - Questions by tag

### Search
- `GET /search/?q=<query>` - Search questions

## Screenshots

The application features a modern dark theme with:
- Clean, readable typography
- Orange accent colors
- Responsive design for all devices
- Smooth animations and transitions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgements

- Inspired by [Stack Overflow](https://stackoverflow.com/)
- Built with [Django](https://www.djangoproject.com/)
- Styled with [Bootstrap 5](https://getbootstrap.com/)

