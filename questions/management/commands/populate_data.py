"""
Management command to populate the database with sample data.
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from questions.models import Question, Answer, Tag, Vote, Comment
import random


class Command(BaseCommand):
    help = 'Populates the database with sample StackOverflow-like data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...\n')
        
        # Create Tags
        tags_data = [
            ('python', 'Python is a multi-paradigm, dynamically typed, multi-purpose programming language.'),
            ('javascript', 'JavaScript is a high-level, dynamic, interpreted programming language.'),
            ('django', 'Django is a high-level Python web framework that encourages rapid development.'),
            ('react', 'React is a JavaScript library for building user interfaces.'),
            ('html', 'HTML is the standard markup language for creating web pages.'),
            ('css', 'CSS is a style sheet language used for describing the presentation of a document.'),
            ('sql', 'SQL is a domain-specific language used in programming for managing databases.'),
            ('git', 'Git is a distributed version control system for tracking changes in source code.'),
            ('api', 'An API is a set of protocols for building and integrating application software.'),
            ('database', 'A database is an organized collection of structured information.'),
            ('node.js', 'Node.js is a JavaScript runtime built on Chrome\'s V8 JavaScript engine.'),
            ('typescript', 'TypeScript is a typed superset of JavaScript that compiles to plain JavaScript.'),
            ('docker', 'Docker is a platform for developing, shipping, and running applications in containers.'),
            ('linux', 'Linux is a family of open-source Unix-like operating systems.'),
            ('aws', 'Amazon Web Services is a comprehensive cloud computing platform.'),
        ]
        
        tags = {}
        for name, desc in tags_data:
            tag, created = Tag.objects.get_or_create(name=name, defaults={'description': desc})
            tags[name] = tag
            if created:
                self.stdout.write(f'  Created tag: {name}')
        
        # Create Users
        users_data = [
            ('john_dev', 'john@example.com', 'John', 'Developer', 'Full-stack developer with 5 years of experience in Python and JavaScript.', 'San Francisco, CA'),
            ('sarah_coder', 'sarah@example.com', 'Sarah', 'Chen', 'Backend engineer passionate about Django and APIs.', 'New York, NY'),
            ('mike_js', 'mike@example.com', 'Mike', 'Johnson', 'Frontend developer specializing in React and TypeScript.', 'Austin, TX'),
            ('emma_data', 'emma@example.com', 'Emma', 'Wilson', 'Data scientist and Python enthusiast.', 'Seattle, WA'),
            ('alex_devops', 'alex@example.com', 'Alex', 'Kumar', 'DevOps engineer with expertise in Docker and AWS.', 'Boston, MA'),
            ('lisa_ml', 'lisa@example.com', 'Lisa', 'Anderson', 'Machine learning engineer and open source contributor.', 'Denver, CO'),
            ('david_db', 'david@example.com', 'David', 'Brown', 'Database administrator and SQL expert.', 'Chicago, IL'),
            ('nina_web', 'nina@example.com', 'Nina', 'Garcia', 'Web developer passionate about CSS and UI/UX.', 'Miami, FL'),
        ]
        
        users = []
        for username, email, first, last, bio, location in users_data:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': email,
                    'first_name': first,
                    'last_name': last,
                }
            )
            if created:
                user.set_password('password123')
                user.save()
                user.profile.bio = bio
                user.profile.location = location
                user.profile.reputation = random.randint(100, 5000)
                user.profile.save()
                self.stdout.write(f'  Created user: {username}')
            users.append(user)
        
        # Create Questions with Answers
        questions_data = [
            {
                'title': 'How do I merge two dictionaries in Python?',
                'body': '''I have two Python dictionaries and I want to merge them into a single dictionary.

```python
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
```

What's the best way to combine these into one dictionary? I'm using Python 3.9+.

I've tried using `update()` but it modifies the original dictionary. I need a new dictionary without changing the originals.''',
                'tags': ['python'],
                'answers': [
                    {
                        'body': '''In Python 3.9+, you can use the `|` operator to merge dictionaries:

```python
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

merged = dict1 | dict2
print(merged)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}
```

This creates a new dictionary without modifying the originals. If there are duplicate keys, the values from `dict2` will override those from `dict1`.''',
                        'is_accepted': True,
                    },
                    {
                        'body': '''For Python 3.5+, you can use dictionary unpacking:

```python
merged = {**dict1, **dict2}
```

This is the most common approach and works great for most use cases.''',
                        'is_accepted': False,
                    },
                ],
            },
            {
                'title': 'What is the difference between let, const, and var in JavaScript?',
                'body': '''I'm learning JavaScript and I'm confused about when to use `let`, `const`, and `var`.

Can someone explain the differences between these three ways of declaring variables? When should I use each one?

I've seen different tutorials use different approaches and I want to understand the best practices.''',
                'tags': ['javascript'],
                'answers': [
                    {
                        'body': '''Here's a breakdown of the differences:

**`var`** (old way):
- Function-scoped
- Can be redeclared and updated
- Hoisted to the top of its scope

**`let`** (ES6+):
- Block-scoped
- Can be updated but not redeclared in the same scope
- Not hoisted

**`const`** (ES6+):
- Block-scoped
- Cannot be updated or redeclared
- Must be initialized at declaration

**Best Practice:** Use `const` by default, use `let` when you need to reassign, avoid `var` in modern code.

```javascript
const PI = 3.14159;  // Never changes
let count = 0;       // Will be updated
count++;             // Works fine
```''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'How to create a REST API with Django REST Framework?',
                'body': '''I'm building a web application and I need to create a REST API. I've heard Django REST Framework is the way to go.

Can someone provide a basic example of how to set up a simple API endpoint? I have a model like this:

```python
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
```

How do I create API endpoints for CRUD operations?''',
                'tags': ['python', 'django', 'api'],
                'answers': [
                    {
                        'body': '''Here's a complete example to get you started:

**1. Install DRF:**
```bash
pip install djangorestframework
```

**2. Create a serializer (serializers.py):**
```python
from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
```

**3. Create a viewset (views.py):**
```python
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
```

**4. Set up URLs (urls.py):**
```python
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = router.urls
```

This gives you full CRUD operations at `/api/books/`.''',
                        'is_accepted': True,
                    },
                    {
                        'body': '''Don't forget to add `'rest_framework'` to your `INSTALLED_APPS` in settings.py!

Also, you might want to add authentication:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
}
```''',
                        'is_accepted': False,
                    },
                ],
            },
            {
                'title': 'React useState not updating immediately - why?',
                'body': '''I'm having an issue where my React state doesn't seem to update immediately. Here's my code:

```javascript
const [count, setCount] = useState(0);

const handleClick = () => {
    setCount(count + 1);
    console.log(count);  // Still shows old value!
};
```

Why does `console.log` show the old value even after calling `setCount`?''',
                'tags': ['javascript', 'react'],
                'answers': [
                    {
                        'body': '''This is expected behavior! `useState` updates are **asynchronous**.

When you call `setCount`, React schedules an update but doesn't immediately change the value. The `count` variable in your closure still references the old value.

**Solution 1: Use useEffect to react to changes**
```javascript
useEffect(() => {
    console.log('Count updated:', count);
}, [count]);
```

**Solution 2: Use the functional update form**
```javascript
setCount(prevCount => {
    const newCount = prevCount + 1;
    console.log('New count:', newCount);
    return newCount;
});
```

The functional form is especially useful when the new state depends on the previous state.''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'How to center a div horizontally and vertically in CSS?',
                'body': '''This is probably a basic question but I always forget how to do this.

What's the best way to center a div both horizontally and vertically inside its parent container?

I need it to work in modern browsers (Chrome, Firefox, Safari, Edge).''',
                'tags': ['css', 'html'],
                'answers': [
                    {
                        'body': '''The easiest modern solution is **Flexbox**:

```css
.parent {
    display: flex;
    justify-content: center;  /* horizontal */
    align-items: center;      /* vertical */
    height: 100vh;            /* or any height */
}

.child {
    /* Your styles */
}
```

This works in all modern browsers and is the recommended approach.''',
                        'is_accepted': True,
                    },
                    {
                        'body': '''You can also use **CSS Grid** which is even simpler:

```css
.parent {
    display: grid;
    place-items: center;
    height: 100vh;
}
```

`place-items: center` is shorthand for both `align-items` and `justify-items`.''',
                        'is_accepted': False,
                    },
                    {
                        'body': '''For older browser support, you can use the transform method:

```css
.child {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
}
```

But Flexbox or Grid are preferred for modern development.''',
                        'is_accepted': False,
                    },
                ],
            },
            {
                'title': 'Git: How to undo the last commit?',
                'body': '''I just made a commit but realized I made a mistake. How can I undo it?

I haven't pushed yet, so it's only in my local repository.

What's the safest way to undo this commit?''',
                'tags': ['git'],
                'answers': [
                    {
                        'body': '''There are several ways depending on what you want to do:

**1. Undo commit but keep changes staged:**
```bash
git reset --soft HEAD~1
```

**2. Undo commit and unstage changes (but keep files):**
```bash
git reset HEAD~1
# or
git reset --mixed HEAD~1
```

**3. Completely undo commit and discard changes (DANGEROUS):**
```bash
git reset --hard HEAD~1
```

**4. If you already pushed, use revert instead:**
```bash
git revert HEAD
```

For most cases, `git reset --soft HEAD~1` is the safest as it keeps all your changes.''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'How to read a JSON file in Python?',
                'body': '''I have a JSON file called `data.json` and I need to read it in Python.

What's the proper way to load JSON data from a file? Also, how do I handle errors if the file doesn't exist?''',
                'tags': ['python'],
                'answers': [
                    {
                        'body': '''Use the built-in `json` module:

```python
import json

# Basic reading
with open('data.json', 'r') as file:
    data = json.load(file)

print(data)
```

**With error handling:**
```python
import json
from pathlib import Path

def read_json(filepath):
    path = Path(filepath)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")

# Usage
try:
    data = read_json('data.json')
except (FileNotFoundError, ValueError) as e:
    print(f"Error: {e}")
```''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'What is Docker and why should I use it?',
                'body': '''I keep hearing about Docker but I'm not sure what it actually does.

Can someone explain:
1. What is Docker?
2. What problems does it solve?
3. When should I use it?

I'm a web developer working with Python/Django if that helps.''',
                'tags': ['docker', 'python', 'django'],
                'answers': [
                    {
                        'body': '''**What is Docker?**
Docker is a platform that uses containers to package applications with all their dependencies, ensuring they run the same way everywhere.

**Problems it solves:**
1. "It works on my machine" syndrome - containers run identically everywhere
2. Dependency conflicts - each container is isolated
3. Easy deployment - ship the same container to dev, staging, and production
4. Scalability - easily spin up multiple instances

**When to use it:**
- Team projects with multiple developers
- Microservices architecture
- CI/CD pipelines
- When you need consistent environments

**Example for Django:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

```yaml
# docker-compose.yml
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:15
```

Run with: `docker-compose up`''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'SQL JOIN types explained with examples',
                'body': '''Can someone explain the different types of SQL JOINs? I always get confused between:
- INNER JOIN
- LEFT JOIN
- RIGHT JOIN
- FULL OUTER JOIN

A visual explanation or simple examples would be really helpful!''',
                'tags': ['sql', 'database'],
                'answers': [
                    {
                        'body': '''Let me explain with two tables:

**employees:** (id, name, dept_id)
**departments:** (id, dept_name)

---

**INNER JOIN** - Only matching rows from both tables:
```sql
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.id;
```
Result: Only employees who have a valid department

---

**LEFT JOIN** - All rows from left table + matches from right:
```sql
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.id;
```
Result: All employees, NULL for those without a department

---

**RIGHT JOIN** - All rows from right table + matches from left:
```sql
SELECT e.name, d.dept_name
FROM employees e
RIGHT JOIN departments d ON e.dept_id = d.id;
```
Result: All departments, even those with no employees

---

**FULL OUTER JOIN** - All rows from both tables:
```sql
SELECT e.name, d.dept_name
FROM employees e
FULL OUTER JOIN departments d ON e.dept_id = d.id;
```
Result: Everything from both tables, NULLs where no match

**Pro tip:** LEFT JOIN is most commonly used. Start there!''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'How to deploy a Django app to AWS?',
                'body': '''I've built a Django application locally and now I want to deploy it to AWS.

What's the recommended approach? I've heard of EC2, Elastic Beanstalk, and ECS but I'm not sure which to choose.

Looking for a beginner-friendly solution that's also production-ready.''',
                'tags': ['python', 'django', 'aws'],
                'answers': [
                    {
                        'body': '''For beginners, I recommend **Elastic Beanstalk** - it handles most of the infrastructure for you.

**Quick deployment steps:**

1. **Install EB CLI:**
```bash
pip install awsebcli
```

2. **Prepare your app:**
```
# requirements.txt - add gunicorn
gunicorn==21.0.0

# .ebextensions/django.config
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: myproject.wsgi:application
```

3. **Initialize and deploy:**
```bash
eb init -p python-3.11 my-django-app
eb create my-environment
eb deploy
```

**Don't forget:**
- Set `ALLOWED_HOSTS` to include your EB domain
- Use environment variables for secrets
- Set up RDS for your database (not SQLite!)
- Configure S3 for static/media files

This gives you auto-scaling, load balancing, and managed updates!''',
                        'is_accepted': True,
                    },
                    {
                        'body': '''If you want more control, consider **EC2 + Docker**:

1. Launch an EC2 instance (Ubuntu recommended)
2. Install Docker
3. Push your image to ECR
4. Pull and run on EC2

Or for even simpler deployment, try **Railway** or **Render** - they're like Heroku alternatives that are often easier than AWS for small projects.''',
                        'is_accepted': False,
                    },
                ],
            },
            {
                'title': 'TypeScript: What are generics and when to use them?',
                'body': '''I'm learning TypeScript and I keep seeing code with angle brackets like `Array<T>` or `Promise<T>`.

What are generics in TypeScript? When should I use them in my own code?''',
                'tags': ['typescript', 'javascript'],
                'answers': [
                    {
                        'body': '''**Generics** allow you to write reusable code that works with multiple types while maintaining type safety.

**Without generics (bad):**
```typescript
function getFirst(arr: any[]): any {
    return arr[0];
}
const num = getFirst([1, 2, 3]);  // type is 'any' 😢
```

**With generics (good):**
```typescript
function getFirst<T>(arr: T[]): T {
    return arr[0];
}
const num = getFirst([1, 2, 3]);     // type is 'number' 🎉
const str = getFirst(['a', 'b']);    // type is 'string' 🎉
```

**When to use generics:**
1. When a function works with multiple types
2. When you want to preserve type information
3. For reusable data structures

**Common examples:**
```typescript
// Generic interface
interface Response<T> {
    data: T;
    status: number;
}

// Generic class
class Container<T> {
    constructor(private value: T) {}
    getValue(): T { return this.value; }
}

// With constraints
function getLength<T extends { length: number }>(item: T): number {
    return item.length;
}
```''',
                        'is_accepted': True,
                    },
                ],
            },
            {
                'title': 'How to handle async/await errors properly in JavaScript?',
                'body': '''I'm using async/await in my JavaScript code but I'm not sure how to handle errors properly.

What's the best practice for error handling with async functions?

```javascript
async function fetchData() {
    const response = await fetch('/api/data');
    return response.json();
}
```

How do I catch errors in this function?''',
                'tags': ['javascript', 'api'],
                'answers': [
                    {
                        'body': '''There are two main approaches:

**1. Try-catch inside the async function:**
```javascript
async function fetchData() {
    try {
        const response = await fetch('/api/data');
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Fetch error:', error);
        throw error;  // Re-throw or return a default value
    }
}
```

**2. Handle errors when calling the function:**
```javascript
// Using .catch()
fetchData()
    .then(data => console.log(data))
    .catch(error => console.error(error));

// Using try-catch in another async function
async function main() {
    try {
        const data = await fetchData();
        console.log(data);
    } catch (error) {
        console.error('Error:', error);
    }
}
```

**Best Practice:** Combine both - handle expected errors inside, let unexpected ones bubble up.

```javascript
async function fetchData() {
    const response = await fetch('/api/data');
    
    if (!response.ok) {
        // Handle expected HTTP errors
        if (response.status === 404) {
            return null;  // Or throw a custom error
        }
        throw new Error(`HTTP ${response.status}`);
    }
    
    return response.json();
}
```''',
                        'is_accepted': True,
                    },
                ],
            },
        ]
        
        for q_data in questions_data:
            author = random.choice(users)
            question, created = Question.objects.get_or_create(
                title=q_data['title'],
                defaults={
                    'body': q_data['body'],
                    'author': author,
                    'views': random.randint(50, 2000),
                }
            )
            
            if created:
                # Add tags
                for tag_name in q_data['tags']:
                    if tag_name in tags:
                        question.tags.add(tags[tag_name])
                
                # Add answers
                for ans_data in q_data['answers']:
                    # Pick a different user for the answer
                    answer_author = random.choice([u for u in users if u != author])
                    answer = Answer.objects.create(
                        question=question,
                        body=ans_data['body'],
                        author=answer_author,
                        is_accepted=ans_data['is_accepted']
                    )
                    
                    # Add some votes to answers
                    voters = random.sample(users, min(len(users), random.randint(2, 5)))
                    for voter in voters:
                        if voter != answer_author:
                            Vote.objects.create(
                                user=voter,
                                answer=answer,
                                vote_type=1  # upvote
                            )
                
                # Add votes to questions
                voters = random.sample(users, min(len(users), random.randint(3, 6)))
                for voter in voters:
                    if voter != author:
                        Vote.objects.create(
                            user=voter,
                            question=question,
                            vote_type=random.choice([1, 1, 1, -1])  # More upvotes
                        )
                
                # Add some comments
                if random.random() > 0.5:
                    commenter = random.choice([u for u in users if u != author])
                    Comment.objects.create(
                        body="Great question! I had the same issue.",
                        author=commenter,
                        question=question
                    )
                
                self.stdout.write(f'  Created question: {question.title[:50]}...')
        
        self.stdout.write(self.style.SUCCESS('\n✅ Sample data created successfully!'))
        self.stdout.write(f'\nCreated:')
        self.stdout.write(f'  - {Tag.objects.count()} tags')
        self.stdout.write(f'  - {User.objects.count()} users')
        self.stdout.write(f'  - {Question.objects.count()} questions')
        self.stdout.write(f'  - {Answer.objects.count()} answers')
        self.stdout.write(f'  - {Vote.objects.count()} votes')
        self.stdout.write(f'  - {Comment.objects.count()} comments')
        self.stdout.write(f'\n📌 Sample user login: username="john_dev", password="password123"')

