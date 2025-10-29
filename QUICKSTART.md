# Quick Start Guide - Texvo Solutions Website

Get your Texvo Solutions website up and running in 5 minutes!

## Option 1: Automated Setup (Recommended)

```bash
# Make setup script executable (if not already)
chmod +x setup.sh

# Run setup script
./setup.sh
```

The script will:
- Create virtual environment
- Install dependencies
- Generate secret key
- Run migrations
- Populate demo data
- Prompt to create superuser

## Option 2: Manual Setup

### Step 1: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
cp .env.example .env
# Edit .env and set your SECRET_KEY
```

### Step 4: Setup Database

```bash
python3 manage.py migrate
python3 manage.py populate_demo_data
python3 manage.py createsuperuser
```

### Step 5: Run Server

```bash
python3 manage.py runserver
```

## Access Your Website

- **Website**: http://127.0.0.1:8000
- **Admin Panel**: http://127.0.0.1:8000/admin

## First Steps After Setup

1. **Login to Admin** at `/admin` with your superuser credentials

2. **Customize Content**:
   - Update Company Information (email, phone, address)
   - Edit Hero Section headline
   - Modify Services descriptions
   - Update About Section

3. **Upload Images**:
   - Technology logos in Technologies section
   - Team photo in About Section
   - Hero background image (optional)

4. **Add Testimonials** (optional):
   - Go to Testimonials section in admin
   - Add client success stories

## Demo Data Included

The setup includes:
- ✓ Hero Section with default content
- ✓ 3 Services (Education, Web Apps, Mobile)
- ✓ About Section with company info
- ✓ 4 Why Choose Us points
- ✓ Company contact information

## Production Deployment

### Railway

```bash
railway login
railway init
railway add  # Select PostgreSQL
railway up
```

### Render

1. Connect GitHub repository
2. Add PostgreSQL database
3. Set environment variables
4. Deploy

### Environment Variables for Production

```bash
SECRET_KEY=<generate-new-secret-key>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DATABASE_URL=postgresql://...
```

## Need Help?

- 📖 Full documentation: See [README.md](README.md)
- 📧 Email: contact@texvo.co.in

---

**Ready to launch!** 🚀
