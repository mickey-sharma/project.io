# Texvo Solutions Pvt Ltd - Company Website

A modern, professional company website built with Django 5.0+ and Tailwind CSS for Texvo Solutions - an education and custom software development company.

## Features

- **Dynamic Content Management**: All website content is managed through Django admin
- **Modern Design**: Clean, professional design with Tailwind CSS
- **Responsive**: Fully responsive design works on all devices
- **SEO Optimized**: Proper meta tags and semantic HTML
- **Contact Form**: Built-in contact form with validation
- **Database-Driven**: All sections are database-driven for easy updates

## Tech Stack

- **Backend**: Django 5.0.7 with Python 3.11+
- **Frontend**: Django Templates with Tailwind CSS (CDN)
- **Database**: PostgreSQL (production) / SQLite (development)
- **Deployment**: Ready for Railway, Render, or DigitalOcean

## Project Structure

```
texvo_website/
├── manage.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── Procfile
├── runtime.txt
├── texvo_project/          # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── company_site/           # Company website app
    ├── __init__.py
    ├── models.py           # All database models
    ├── views.py            # Homepage view
    ├── urls.py
    ├── forms.py            # Contact form
    ├── admin.py            # Admin registration
    ├── migrations/
    ├── templates/
    │   └── company_site/
    │       └── index.html  # Single homepage template
    └── static/
        └── company_site/
            ├── css/
            ├── js/
            └── images/
```

## Installation & Setup

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd project.io
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your settings
nano .env  # or use your preferred text editor
```

Required environment variables:
- `SECRET_KEY`: Django secret key (generate a new one for production)
- `DEBUG`: Set to `True` for development, `False` for production
- `DATABASE_URL`: Database connection string
- Email settings (optional, for contact form notifications)

### Step 5: Run Migrations

```bash
# Create database tables
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser

```bash
# Create admin user to access Django admin
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### Step 7: Collect Static Files (Production)

```bash
# Only needed for production deployment
python manage.py collectstatic --noinput
```

### Step 8: Run Development Server

```bash
# Start the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to view the website.
Visit `http://127.0.0.1:8000/admin` to access the admin panel.

## Initial Data Setup

After setting up the project, you need to add content through the Django admin:

1. **Log in to Django Admin** at `/admin` with your superuser credentials

2. **Add Hero Section**:
   - Navigate to "Hero Sections"
   - Click "Add Hero Section"
   - Fill in headline, subheadline, and CTA button texts
   - Mark as "Active"
   - Save

3. **Add Services** (Recommended: 3 services):
   - Navigate to "Services"
   - Add each service with:
     - Title (e.g., "Education Services")
     - Icon name (e.g., "graduation-cap", "code", "mobile")
     - Description
     - Features (as JSON list: `["Feature 1", "Feature 2"]`)
     - Display order
   - Example services:
     - Education Services (icon: graduation-cap)
     - Web Applications (icon: code)
     - Mobile Development (icon: mobile)

4. **Add About Section**:
   - Navigate to "About Sections"
   - Add company overview and mission statement
   - Set years of experience and projects completed
   - Upload team image (optional)
   - Mark as "Active"

5. **Add Why Choose Us Points** (Recommended: 4 points):
   - Navigate to "Why Choose Us Points"
   - Add each point with title, description, and icon
   - Example icons: "user-check", "users-cog", "rocket", "headset"

6. **Add Technologies**:
   - Navigate to "Technologies"
   - Upload technology logos
   - Select category (Frontend, Backend, Mobile, etc.)
   - Set display order

7. **Add Company Information**:
   - Navigate to "Company Information"
   - Add email, phone, address
   - Add social media URLs (optional)

8. **Testimonials** (Optional):
   - Navigate to "Testimonials"
   - Add client testimonials as they become available

## Database Models

### HeroSection
Main hero section with headline, subheadline, and CTA buttons.

### Service
Services offered by the company with features list.

### AboutSection
Company overview, mission, and statistics.

### WhyChooseUs
Key benefits and differentiators.

### Technology
Technology stack with logos.

### Testimonial
Client testimonials and case studies.

### ContactSubmission
Contact form submissions (auto-created from website).

### CompanyInfo
Company contact information and social media links.

## Database Setup

### Development (SQLite)

SQLite is used by default for development. No additional setup required.

### Production (PostgreSQL)

For production, use PostgreSQL:

1. **Install PostgreSQL** on your server

2. **Create Database**:
   ```bash
   psql -U postgres
   CREATE DATABASE texvo_website;
   CREATE USER texvo_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE texvo_website TO texvo_user;
   ```

3. **Update DATABASE_URL** in `.env`:
   ```
   DATABASE_URL=postgresql://texvo_user:your_password@localhost:5432/texvo_website
   ```

4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

## Deployment

### Railway Deployment

1. **Install Railway CLI**:
   ```bash
   npm i -g @railway/cli
   ```

2. **Login to Railway**:
   ```bash
   railway login
   ```

3. **Initialize Project**:
   ```bash
   railway init
   ```

4. **Add PostgreSQL**:
   ```bash
   railway add
   # Select PostgreSQL
   ```

5. **Set Environment Variables**:
   ```bash
   railway variables set SECRET_KEY="your-secret-key"
   railway variables set DEBUG="False"
   railway variables set ALLOWED_HOSTS=".railway.app"
   ```

6. **Deploy**:
   ```bash
   railway up
   ```

### Render Deployment

1. Create new Web Service on Render
2. Connect your repository
3. Set build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
4. Set start command: `gunicorn texvo_project.wsgi`
5. Add environment variables in Render dashboard
6. Add PostgreSQL database in Render
7. Deploy

### DigitalOcean App Platform

1. Create new App from GitHub
2. Select repository and branch
3. Set environment variables
4. Add PostgreSQL database
5. Deploy

## Environment Variables

Required environment variables for production:

```bash
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,.railway.app
DATABASE_URL=postgresql://user:pass@host:port/dbname

# Email (optional)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@texvo.co.in
```

## Customization

### Updating Colors

Edit the Tailwind config in `index.html`:

```javascript
tailwind.config = {
    theme: {
        extend: {
            colors: {
                primary: '#1E40AF',  // Deep blue
                accent: '#06B6D4',   // Cyan
            }
        }
    }
}
```

### Adding New Sections

1. Create model in `company_site/models.py`
2. Register in `company_site/admin.py`
3. Run migrations
4. Update view to fetch data
5. Add section to template

## Contact Form

The contact form:
- Has built-in validation
- Saves submissions to database
- Can send email notifications (if configured)
- Shows success/error messages
- Protected with CSRF tokens

View submissions in Django admin under "Contact Submissions".

## Static Files

- **Development**: Static files served automatically
- **Production**: Collected with `collectstatic` and served via WhiteNoise

## Media Files

User-uploaded images (logos, team photos, etc.) are stored in `/media/`:
- `/media/hero/` - Hero section images
- `/media/about/` - About section images
- `/media/tech_logos/` - Technology logos
- `/media/testimonials/` - Client avatars

## Security

- CSRF protection enabled
- SQL injection protection via ORM
- XSS protection in templates
- Secure headers in production
- Password hashing with PBKDF2
- Session security

## Performance

- WhiteNoise for static file serving
- Lazy loading for images
- Minified CSS via Tailwind
- Efficient database queries
- Caching ready

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## Troubleshooting

### Database Errors

```bash
# Reset database
python manage.py flush
python manage.py migrate
python manage.py createsuperuser
```

### Static Files Not Loading

```bash
# Collect static files
python manage.py collectstatic --clear --noinput
```

### Module Not Found Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

## Support

For issues or questions:
- Email: contact@texvo.co.in
- Create an issue in the repository

## License

Copyright © 2025 Texvo Solutions Pvt Ltd. All rights reserved.

## Credits

Built with:
- Django 5.0
- Tailwind CSS
- Font Awesome
- Python 3.11

---

**Texvo Solutions Pvt Ltd** - Transform Your Business with Custom Technology Solutions
