#!/bin/bash

#Step 1: Install System Dependencies

sudo apt update

sudo apt install -y \
    libnss3 \
    libnspr4 \
    libatk-bridge2.0-0t64 \
    libatk1.0-0t64 \
    libcups2t64 \
    libdrm2 \
    libgbm1 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libasound2t64 \
    libpango-1.0-0 \
    libcairo2 \
    libxcursor1 \
    libxi6 \
    libxrender1 \
    libxss1 \
    libxtst6 \
    libgtk-3-0t64 \
    fonts-noto-color-emoji \
    fonts-unifont


# Step 2: Install Python and Create Virtual Environment

# Install Python 3.11
sudo apt install -y python3.11 python3.11-venv python3.11-dev

# Create project
mkdir -p ~/healthcare_project
cd ~/healthcare_project

mkdir -p src reports config tests

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Step 3: Install Python Packages

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install packages
pip install playwright pandas openpyxl tenacity

# Install Playwright browsers (this will work now)
playwright install


sudo apt update && sudo apt install -y \
    ca-certificates \
    fonts-liberation \
    libappindicator3-1 \
    libasound2t64 \
    libatk-bridge2.0-0t64 \
    libatk1.0-0t64 \
    libc6 \
    libcairo2 \
    libcups2t64 \
    libdbus-1-3 \
    libexpat1 \
    libfontconfig1 \
    libgbm1 \
    libgcc-s1 \
    libglib2.0-0 \
    libgtk-3-0t64 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libstdc++6 \
    libx11-6 \
    libx11-xcb1 \
    libxcb1 \
    libxcomposite1 \
    libxcursor1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxi6 \
    libxrandr2 \
    libxrender1 \
    libxss1 \
    libxtst6 \
    lsb-release \
    wget \
    xdg-utils

# Install only chromium (smaller, works headless)
playwright install chromium

# Verify it works
python -c "from playwright.sync_api import sync_playwright; print('✓ Playwright imports OK')"

cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
.venv

# Virtual Environment
venv/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Project specific
config/session.json
reports/*.xlsx
reports/*.csv
reports/*.png
reports/*.html
*.log

# OS
.DS_Store
Thumbs.db

# Secrets
*.key
*.pem
.env
config/secret_*.py

# Playwright
.playwright/
test-results/

# Temporary files
*.tmp
*.temp
EOF

echo "✓ .gitignore created"

pip list | grep -E "playwright|pandas|tenacity"

# Check file structure
ls -la
ls -la src/
ls -la config/
ls -la reports/