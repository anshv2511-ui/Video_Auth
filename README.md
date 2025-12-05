# Video Authentication System

A Django web application that allows users to upload videos and automatically detects duplicates using SHA-256 digital fingerprints.

## Features

- **User Authentication**: Complete registration, login, and profile management
- **Video Upload**: Support for multiple video formats (MP4, AVI, MOV, MKV, WMV, FLV, WEBM)
- **Duplicate Detection**: Automatic SHA-256 hash generation and duplicate detection
- **Status Tracking**: Videos marked as "Verified" (unique) or "Duplicate"
- **Responsive UI**: Bootstrap-powered, mobile-friendly interface
- **Video Management**: List, view, search, and delete uploaded videos
- **Admin Interface**: Full Django admin integration for system management

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (default, easily switchable to PostgreSQL/MySQL)
- **Frontend**: Bootstrap 5.1 + Font Awesome icons
- **File Handling**: Django FileField with custom upload paths
- **Security**: CSRF protection, login decorators, secure file handling

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 4. Create Media Directory

```bash
mkdir media
mkdir media/videos
```

### 5. Run Development Server

```bash
python manage.py runserver
```

### 6. Access the Application

- **Main Application**: http://127.0.0.1:8000/
- **Admin Interface**: http://127.0.0.1:8000/admin/

## How It Works

### Video Upload Process

1. **User Upload**: User selects video file and provides title/description
2. **SHA-256 Generation**: System reads file in 4KB chunks and generates hash
3. **Duplicate Check**: Hash is compared against existing videos in database
4. **Status Assignment**: 
   - If hash exists → Status: "Duplicate"
   - If hash is unique → Status: "Verified"
5. **Storage**: Video saved to `media/videos/user_id/filename`

### Duplicate Detection Algorithm

```python
def generate_sha256_hash(self):
    hash_sha256 = hashlib.sha256()
    self.video_file.seek(0)
    for chunk in iter(lambda: self.video_file.read(4096), b""):
        hash_sha256.update(chunk)
    self.video_file.seek(0)
    return hash_sha256.hexdigest()
```

## Project Structure

```
Video_Auth/
├── manage.py
├── requirements.txt
├── Video_Auth/
│   ├── __init__.py
│   ├── settings.py      # Django settings with MEDIA configuration
│   ├── urls.py          # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── accounts/            # User authentication app
│   ├── models.py        # UserProfile model
│   ├── views.py         # Login, register, profile views
│   ├── forms.py         # Custom user registration form
│   ├── urls.py          # Account URLs
│   ├── admin.py         # User admin interface
│   └── templates/accounts/
│       ├── base.html    # Base template with Bootstrap
│       ├── login.html   # Login form
│       ├── register.html # Registration form
│       └── profile.html # User profile page
├── videos/              # Video management app
│   ├── models.py        # Video model with SHA-256 logic
│   ├── views.py         # Upload, list, detail, delete views
│   ├── forms.py         # Video upload form with validation
│   ├── urls.py          # Video URLs
│   ├── admin.py         # Video admin interface
│   └── templates/videos/
│       ├── video_list.html    # Paginated video list
│       ├── upload_video.html  # Upload form with progress
│       ├── video_detail.html  # Video details and player
│       └── confirm_delete.html # Delete confirmation
└── media/               # User uploaded videos (auto-created)
    └── videos/
        └── [user_id]/   # User-specific directories
```

## Key Components

### Models

**Video Model** (`videos/models.py`):
- Automatic SHA-256 hash generation
- Duplicate detection on save
- File size tracking
- User association
- Status management (verified/duplicate)

**UserProfile Model** (`accounts/models.py`):
- Extended user information
- Registration date tracking

### Views

**Video Views** (`videos/views.py`):
- `video_list_view`: Paginated list with search and filters
- `upload_video_view`: Upload handling with hash generation
- `video_detail_view`: Detailed view with duplicate information
- `delete_video_view`: Secure deletion with confirmation

**Account Views** (`accounts/views.py`):
- Custom login/logout views
- Registration with automatic profile creation
- User profile display

### Forms

**VideoUploadForm** (`videos/forms.py`):
- File type validation
- File size validation (50MB limit)
- Bootstrap styling
- Custom error messages

**CustomUserCreationForm** (`accounts/forms.py`):
- Extended registration with email
- Bootstrap styling
- Additional user fields

## Configuration

### Settings (`Video_Auth/settings.py`)

Key configurations:
- `MEDIA_URL = '/media/'`
- `MEDIA_ROOT = BASE_DIR / 'media'`
- File upload limits: 50MB
- Login redirects configured
- Apps registered: `accounts`, `videos`

### URL Routing

- `/` → Redirect to login
- `/accounts/` → Authentication URLs
- `/videos/` → Video management URLs
- `/admin/` → Django admin
- `/media/` → Static file serving (development)

## Security Features

- CSRF protection on all forms
- Login required decorators
- User isolation (users only see their videos)
- File type validation
- File size limits
- Secure file handling

## Development Notes

- SQLite database for development (easily switchable)
- Bootstrap CDN for styling (no local static files needed)
- Responsive design for mobile compatibility
- Font Awesome icons throughout UI
- Django messages framework for user feedback
- Pagination for large video lists
- Search and filter functionality

## Production Considerations

1. **Change SECRET_KEY** in settings.py
2. **Set DEBUG = False**
3. **Configure proper database** (PostgreSQL recommended)
4. **Set up static files serving**
5. **Configure media files serving** (nginx/apache)
6. **Set ALLOWED_HOSTS**
7. **Enable HTTPS**
8. **Set up proper logging**

## Troubleshooting

### Common Issues

1. **Import Errors**: Install Django with `pip install django`
2. **Media Files Not Serving**: Ensure `MEDIA_ROOT` directory exists
3. **File Upload Errors**: Check file permissions on media directory
4. **Database Errors**: Run `python manage.py migrate`

### Development vs Production

- Development: Uses Django's built-in server and SQLite
- Production: Requires proper web server (nginx/apache) and database (PostgreSQL/MySQL)

## License

This project is for educational purposes. Modify and use as needed.