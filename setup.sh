#!/bin/bash

# Texvo Solutions Website - Quick Setup Script
# This script automates the initial setup process

echo "=========================================="
echo "Texvo Solutions Website - Setup Script"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python version
echo "Checking Python version..."
python3 --version
if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python is installed${NC}"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment already exists, skipping...${NC}"
else
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt --quiet
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    # Generate a random secret key
    SECRET_KEY=$(python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
    # Update .env with generated secret key
    sed -i "s/your-secret-key-here-change-in-production/$SECRET_KEY/" .env
    echo -e "${GREEN}✓ .env file created with random SECRET_KEY${NC}"
else
    echo -e "${YELLOW}.env file already exists, skipping...${NC}"
fi
echo ""

# Run migrations
echo "Running database migrations..."
python3 manage.py makemigrations --noinput
python3 manage.py migrate --noinput
echo -e "${GREEN}✓ Database migrations completed${NC}"
echo ""

# Populate demo data
echo "Populating demo data..."
python3 manage.py populate_demo_data
echo -e "${GREEN}✓ Demo data populated${NC}"
echo ""

# Create superuser prompt
echo ""
echo -e "${YELLOW}=========================================="
echo "Create Admin Superuser"
echo "==========================================${NC}"
echo ""
read -p "Do you want to create a superuser now? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python3 manage.py createsuperuser
fi
echo ""

# Collect static files (for production)
if [ "$1" == "--production" ]; then
    echo "Collecting static files..."
    python3 manage.py collectstatic --noinput
    echo -e "${GREEN}✓ Static files collected${NC}"
    echo ""
fi

echo -e "${GREEN}=========================================="
echo "Setup completed successfully!"
echo "==========================================${NC}"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run development server: python manage.py runserver"
echo "3. Visit http://127.0.0.1:8000 to see your website"
echo "4. Visit http://127.0.0.1:8000/admin to manage content"
echo ""
echo "To customize content:"
echo "- Log in to Django admin at /admin"
echo "- Update company information, services, and other content"
echo "- Upload technology logos and images"
echo ""
echo -e "${YELLOW}Note: Don't forget to update .env with your actual settings for production!${NC}"
echo ""
