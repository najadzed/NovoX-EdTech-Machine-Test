# NovoX EdTech - Mini Learning Management System (Mini LMS)

**Machine Test Submission** | Django + React (Basic Level)

A mini Learning Management System built as a solution to the NovoX EdTech machine test. The system allows Admins to create courses with multiple levels, and Students to view available courses and their levels.

## ✅ Completed Features

### Authentication
- ✅ Login functionality with pre-created users
- ✅ Admin and Student role-based access control
- ✅ Session management with CORS support

### Admin Features
- ✅ Add courses
- ✅ View course list
- ✅ Add levels under courses
- ✅ View levels under each course

### Student Features
- ✅ Login to dashboard
- ✅ View available courses
- ✅ View levels associated with each course

### Technical Features
- ✅ REST API built with Django REST Framework
- ✅ Custom user model with role-based access control
- ✅ CORS enabled for cross-origin requests
- ✅ SQLite database
- ✅ Django admin panel for content management

## 🛠️ Tech Stack

- **Backend**: Django 5.2.6
- **API**: Django REST Framework
- **Database**: SQLite
- **CORS**: django-cors-headers
- **Python**: 3.13.5

## 📋 Project Structure

```
lms/
├── core/                    # Main app
│   ├── models.py           # Database models
│   ├── serializers.py      # DRF serializers
│   ├── views.py            # API views
│   ├── urls.py             # App URL routing
│   └── migrations/         # Database migrations
├── lms/                    # Project settings
│   ├── settings.py         # Django configuration
│   ├── urls.py             # Main URL routing
│   ├── wsgi.py             # WSGI configuration
│   └── asgi.py             # ASGI configuration
├── manage.py               # Django management script
└── db.sqlite3              # SQLite database
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Virtual environment

### Installation

1. **Clone/Navigate to the project**
   ```bash
   cd lms
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

The server will be available at `http://127.0.0.1:8000`

## 🎨 React Frontend Setup

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn package manager

### Installation

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Create environment file** (`.env`)
   ```bash
   REACT_APP_API_URL=http://127.0.0.1:8000
   REACT_APP_API_BASE=http://127.0.0.1:8000/api
   ```

4. **Start the development server**
   ```bash
   npm start
   # or
   yarn start
   ```

The frontend will be available at `http://localhost:3000`

### Frontend Structure

```
frontend/
├── public/                 
├── src/
    ├── login.jsx
    ├── courselist.jsx
    ├── levellist.jsx
│   ├── App.jsx            
│   └── index.js            
├── .env                    
├── package.json           
└── README.md               
````

### Frontend Dependencies

Typical packages for React LMS:
- `react` - UI library
- `react-router-dom` - Routing
- `axios` or `fetch` - HTTP client
- `react-hook-form` - Form handling
- `tailwindcss` or `styled-components` - Styling

## ⚙️ Configuration

### CORS Setup

CORS is configured in `lms/settings.py` to allow requests from React frontend:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

CORS_ALLOW_CREDENTIALS = True
```

**Important**: When making requests from your React frontend, include credentials:

```javascript
fetch('http://127.0.0.1:8000/api/login/', {
  method: 'POST',
  credentials: 'include',  // Include cookies
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(data)
})
```

### Database

The project uses SQLite by default. Configuration in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

To switch to PostgreSQL or MySQL, update the `DATABASES` setting accordingly.

### Custom User Model

The project uses a custom user model defined in `core/models.py` set via:

```python
AUTH_USER_MODEL = 'core.User'
```

## 📚 API Endpoints

### Authentication Endpoints
- `POST /api/login/` - User login (Admin/Student)
- `POST /api/logout/` - User logout
- `GET /api/profile/` - Get user profile

### Course Management (Admin)
- `POST /api/courses/` - Create a new course
- `GET /api/courses/` - List all courses
- `GET /api/courses/<id>/` - Get course details

### Course Levels (Admin)
- `POST /api/courses/<id>/levels/` - Add level to course
- `GET /api/courses/<id>/levels/` - List levels for course

### Student Endpoints
- `GET /api/courses/` - View available courses
- `GET /api/courses/<id>/levels/` - View levels of a course

For complete API details, check `core/urls.py`

## 🔐 Security Notes

- Keep `SECRET_KEY` secure in production
- Set `DEBUG = False` in production
- Update `ALLOWED_HOSTS` for production domain
- Update `CORS_ALLOWED_ORIGINS` with your actual frontend domain
- Use environment variables for sensitive settings

## 📦 Dependencies

Main packages installed:
- `django==5.2.6` - Web framework
- `djangorestframework` - REST API framework
- `django-cors-headers` - CORS handling

See `requirements.txt` for complete list.

## 🧪 Running Tests

```bash
python manage.py test
```

## 📝 Admin Panel

Access the Django admin panel at:
- URL: `http://127.0.0.1:8000/admin/`
- Login with your superuser credentials

## 🐛 Troubleshooting

### CORS Error
If you get a CORS error when calling the API:
1. Make sure `corsheaders` is in `INSTALLED_APPS`
2. Check `CORS_ALLOWED_ORIGINS` includes your frontend URL
3. Add `CORS_ALLOW_CREDENTIALS = True` if sending cookies
4. Verify `corsheaders.middleware.CorsMiddleware` is in `MIDDLEWARE` (before `CommonMiddleware`)

### Database Issues
```bash
# Reset migrations (development only)
python manage.py migrate core zero
python manage.py migrate

# Create fresh database
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## 📋 Machine Test Specifications

**Organization**: NovoX EdTech  
**Technology**: Django + React (Basic Level)  
**Time Limit**: 3 Hours  

### Test Scope
Focus on understanding Django fundamentals, API integration, and basic React usage.

### Not Implemented (Not Required)
- Registration
- Enrollment system
- Progress tracking
- Advanced UI features
- Deployment

## 📤 Submission Details

- **Format**: GitHub repository
- **Developer**: Ahammed Najad
- **Status**: ✅ Completed

### GitHub
Repository link: [Add your GitHub repo URL here]

## 🎓 Learning Outcomes

This project demonstrates:
- Django model creation and relationships
- Django REST Framework API development
- Authentication and authorization in Django
- React hooks and state management
- API integration with React
- CORS handling in Django
- Role-based access control (RBAC)