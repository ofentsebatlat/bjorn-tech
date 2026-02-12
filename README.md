# Django E-Commerce Store

A simple e-commerce web application built with Django featuring user authentication and product management (CRUD operations).

## Features

### 🔐 User Authentication
- User registration with custom form
- Login/logout functionality
- Password reset via email (console backend for development)
- Protected views for logged-in users

### 🛍️ Product Management (CRUD)
- Create new products (logged-in users only)
- View product list with pagination and search
- View detailed product information
- Update existing products (logged-in users only)
- Delete products with confirmation (logged-in users only)

### 🎨 User Interface
- Clean, responsive design
- Navigation bar with authentication-aware links
- Success and error messages using Django messages framework
- Mobile-friendly layout

## Technical Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite
- **Frontend**: Django Templates with HTML, CSS, minimal JavaScript
- **Image Handling**: Pillow for product images
- **Authentication**: Django's built-in authentication system

## Project Structure

```
ecommerce_project/
├── ecommerce_project/          # Django project directory
│   ├── __init__.py
│   ├── settings.py           # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── store/                    # Django app directory
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── models.py            # Product model
│   ├── views.py             # View functions
│   ├── urls.py              # App URL configuration
│   └── forms.py             # Form classes
├── templates/                # Global templates directory
│   ├── base.html           # Base template
│   ├── registration/       # Authentication templates
│   └── store/              # Store app templates
├── static/                  # Static files directory
│   └── css/
│       └── style.css       # Main stylesheet
├── media/                   # Media files directory (product images)
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Installation and Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd ecommerce-project

# Or download and extract the project files
```

### Step 2: Create and Activate Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create a Superuser (Optional)
```bash
python manage.py createsuperuser
```
This creates an admin account for accessing Django's built-in admin interface at `/admin/`.

### Step 6: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### Accessing the Application
- **Home Page**: `http://127.0.0.1:8000/`
- **Product List**: `http://127.0.0.1:8000/products/`
- **Login**: `http://127.0.0.1:8000/accounts/login/`
- **Register**: `http://127.0.0.1:8000/register/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/` (requires superuser)

### User Roles and Permissions

**Anonymous Users (Not Logged In):**
- View home page
- Browse product list
- View product details
- Register for an account
- Log in
- Reset password

**Authenticated Users (Logged In):**
- All anonymous user permissions
- Create new products
- Edit existing products
- Delete products
- Log out

### Product Management

1. **Adding Products**:
   - Log in to your account
   - Click "Add Product" in the navigation or on the product list page
   - Fill in the product details (name, description, price, stock quantity, image)
   - Click "Create Product"

2. **Editing Products**:
   - Navigate to a product detail page
   - Click "Edit Product" (only visible to logged-in users)
   - Modify the desired fields
   - Click "Update Product"

3. **Deleting Products**:
   - Navigate to a product detail page
   - Click "Delete Product" (only visible to logged-in users)
   - Confirm the deletion on the confirmation page

### Password Reset

For development purposes, password reset links are displayed in the Django console rather than being sent via email. This allows you to test the password reset functionality without configuring email settings.

## Development Notes

### Database
- Uses SQLite by default (`db.sqlite3`)
- Database file is created automatically after running migrations
- No additional database configuration required

### Media Files
- Product images are stored in the `media/products/` directory
- The `media/` directory is created automatically when needed
- During development, media files are served by Django

### Static Files
- CSS files are located in `static/css/`
- Static files are collected and served by Django during development

### Security
- Django's built-in CSRF protection is enabled
- Password hashing uses Django's secure default algorithms
- User authentication follows Django best practices

## Customization

### Adding New Fields to Products
1. Edit `store/models.py` to add new fields to the Product model
2. Run `python manage.py makemigrations` and `python manage.py migrate`
3. Update `store/forms.py` to include the new fields in forms
4. Update templates to display the new fields

### Customizing Styling
- Edit `static/css/style.css` to modify the appearance
- The CSS is organized with clear sections for easy modification

### Email Configuration (Production)
For production use, configure email settings in `ecommerce_project/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-server.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@example.com'
EMAIL_HOST_PASSWORD = 'your-email-password'
DEFAULT_FROM_EMAIL = 'your-email@example.com'
```

## Troubleshooting

### Common Issues

1. **Port Already in Use**:
   ```bash
   # Use a different port
   python manage.py runserver 8080
   ```

2. **Migration Issues**:
   ```bash
   # Delete the database and re-run migrations
   rm db.sqlite3
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Static Files Not Loading**:
   ```bash
   # Collect static files
   python manage.py collectstatic
   ```

4. **Image Upload Issues**:
   - Ensure the `media/` directory exists and is writable
   - Check that Pillow is installed (`pip install Pillow`)

## License

This project is for educational purposes. Feel free to use and modify it for learning and portfolio development.

## Support

For issues or questions, please refer to the Django documentation at https://docs.djangoproject.com/
