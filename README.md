# 📚 StockPilot Books — Smart Inventory Store

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Tests](https://img.shields.io/badge/Tests-81%20Passing-2E8B57?style=for-the-badge)](https://github.com/EliArn99/Smart_Inventory_Store/actions)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

> **A Full-Stack Django E-Commerce & Inventory Management Portfolio Project**

**StockPilot Books** combines a cozy online bookstore with a stock-management backend. It demonstrates Django development, transactional checkout logic, inventory tracking, PostgreSQL, Docker, automated tests, and a responsive storefront built with Bootstrap and JavaScript.

**Project status:** Local Docker demo verified · Public deployment in progress.

**[Live Demo — Coming Soon](#-live-demo)** • **[Report a Bug](https://github.com/EliArn99/Smart_Inventory_Store/issues/new)** • **[Request a Feature](https://github.com/EliArn99/Smart_Inventory_Store/issues)**

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [📁 Project Structure](#-project-structure)
- [🚀 Quick Start](#-quick-start)
- [🧪 Testing](#-testing)
- [🌐 Live Demo](#-live-demo)
- [📸 Screenshots](#-screenshots)
- [🧠 Lessons Learned](#-lessons-learned)
- [🗺️ Roadmap](#️-roadmap)
- [📄 License](#-license)
- [📫 Contact](#-contact)

---

## ✨ Features

### 🏪 Cozy Bookstore

- 📚 Product catalogue with pagination and book-detail pages
- 🔍 Search by book information, including title and author
- 🗂️ Category browsing and filtering
- 🎚️ Filters for price range, author, and publication year
- 🔃 Product sorting and customer ratings
- 🎨 Cozy Bookstore theme with warm colors and responsive layouts
- 🖼️ Ten original demo book covers stored as static assets

### 🛒 Cart & Orders

- 👤 Persistent shopping cart for authenticated users
- 🍪 Guest cart stored using browser cookies
- ➕/➖ Dynamic quantity updates
- ✅ Stock validation during order processing
- 🔒 Database transactions to protect inventory consistency
- 📦 Inventory reduction and stock-movement tracking
- 🏠 Shipping information and order history

> **Portfolio demo:** Checkout demonstrates order-processing logic; it is not a real payment gateway or commercial bookstore.

### 👤 User Features

- 🔐 Registration, login, and logout
- 👤 User profile and order history
- ❤️ Wishlist for saved books
- ⭐ Book reviews and ratings

### 📝 Blog System

- 📰 Blog listing and category filters
- 📄 Individual article pages
- 💬 Comments and moderation workflows
- ✍️ Staff-managed blog content

### 🛠️ Admin & Inventory

- 🧰 Django Admin for product and stock management
- 📊 Inventory Dashboard with active products and total units
- ⚠️ Low-stock and out-of-stock product reports
- 🔄 Recent stock movements and inventory adjustments
- 📧 Configurable low-stock email alerts
- 🌱 Idempotent `seed_demo` command for sample catalogue data

### 🔌 API & Backend

- 🐍 Django application with Django REST Framework installed
- 🧩 Serializers for core e-commerce entities
- 🗄️ PostgreSQL-backed product, customer, order, and stock models

> Public REST endpoints are not advertised here until their routes have been verified.

### 🧪 Testing & Quality

- ✅ **81 automated Django tests passing** in the verified local Docker environment
- ✅ Ruff linting and Django system checks
- ✅ Docker image builds and production `collectstatic` verified locally
- ✅ Inventory and checkout scenarios, including insufficient-stock handling

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| **Backend** | ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white) ![DRF](https://img.shields.io/badge/DRF-3.16-A30000) |
| **Database** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white) |
| **Frontend** | ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript&logoColor=black) ![CSS](https://img.shields.io/badge/CSS-Cozy%20Theme-315540) |
| **Application Server** | ![Gunicorn](https://img.shields.io/badge/Gunicorn-23.0-499848) ![WhiteNoise](https://img.shields.io/badge/WhiteNoise-6.9-555555) |
| **Infrastructure** | ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?logo=docker&logoColor=white) ![Nginx](https://img.shields.io/badge/Nginx-Configured-009639?logo=nginx&logoColor=white) |
| **Quality** | Django test suite · Ruff · GitHub Actions |

---

## 📁 Project Structure

```text
Smart_Inventory_Store/
├── smart_inventory/
│   ├── manage.py
│   ├── smart_inventory/
│   │   ├── settings/
│   │   │   ├── base.py                # Shared Django settings
│   │   │   ├── dev.py                 # Local development
│   │   │   └── prod.py                # Production settings
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── store/
│   │   ├── management/commands/
│   │   │   └── seed_demo.py          # Idempotent demo data
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── admin.py
│   │   ├── urls.py
│   │   └── tests/
│   ├── static/
│   │   ├── css/cozy.css
│   │   └── images/demo-books/         # 10 sample book covers
│   └── templates/
│       ├── store/
│       └── admin/
├── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── nginx.conf
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) with Docker Compose
- [Git](https://git-scm.com/)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/EliArn99/Smart_Inventory_Store.git
cd Smart_Inventory_Store
```

### 2️⃣ Configure Environment Variables

Create a `.env` file in the **repository root**. Use your own local-only values:

```dotenv
DJANGO_ENV=dev
DJANGO_SETTINGS_MODULE=smart_inventory.settings.dev
DJANGO_SECRET_KEY=replace-with-a-long-random-development-secret
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=stockpilot_dev
POSTGRES_USER=stockpilot
POSTGRES_PASSWORD=replace-with-a-strong-local-password
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

> Never commit `.env`, `.env.production`, credentials, or personal uploaded images. The production environment uses separate database credentials.

### 3️⃣ Build & Start with Docker

```bash
docker compose up --build -d
```

### 4️⃣ Apply Database Migrations

```bash
docker compose exec web python manage.py migrate
```

### 5️⃣ Load Demo Books (Optional)

```bash
docker compose exec web python manage.py seed_demo
```

This creates **10 sample products** with different inventory levels and initial stock movements. Running it again skips existing demo SKUs. The demo images are included in the repository as static files.

### 6️⃣ Create an Admin User

```bash
docker compose exec web python manage.py createsuperuser
```

### 7️⃣ Open the Application

| Service | Local URL |
|---------|-----------|
| 🏪 Storefront | http://127.0.0.1:8000/store/ |
| 🔍 Search | http://127.0.0.1:8000/store/search/ |
| 🛒 Shopping Cart | http://127.0.0.1:8000/store/cart/ |
| 👑 Django Admin | http://127.0.0.1:8000/admin/ |
| 📊 Inventory Dashboard (staff access) | http://127.0.0.1:8000/store/admin/inventory-report/ |

### 🛑 Stop the Application

```bash
docker compose down
```

Do not add `-v` unless you intentionally want to delete Docker volumes, including local database data.

---

## 🧪 Testing

Run the Django test suite:

```bash
docker compose exec web python manage.py test store --noinput
```

Run Ruff locally when the project's Python environment is active:

```bash
python -m ruff check .
```

**Last verified local result:** `Ran 81 tests — OK`.

---

## 🌐 Live Demo

🚧 **Public deployment is in progress.**

A hosted portfolio demo is planned with a **separate PostgreSQL database** containing only the 10 sample books. No personal product records or uploaded images will be copied from the local development database.

**Live URL:** _Coming soon_

---

## 📸 Screenshots

Screenshots from the verified application will be added here after the final UI review.

| 🏪 Cozy Storefront | 📖 Book Details |
|--------------------|-----------------|
| Screenshot coming soon | Screenshot coming soon |

| 🛒 Shopping Cart | 📊 Inventory Dashboard |
|------------------|------------------------|
| Screenshot coming soon | Screenshot coming soon |

---

## 🧠 Lessons Learned

This project helped me develop practical experience in:

- 🏗️ Organizing Django settings for development and production
- 🐘 Modeling business data and querying PostgreSQL using Django ORM
- 🔒 Using database transactions to make checkout and inventory updates safer
- 📉 Validating stock levels and recording inventory movements
- 🐳 Building and testing containerized applications with Docker
- 🎨 Maintaining a responsive storefront with Django templates, CSS, Bootstrap, and JavaScript
- 🌱 Creating repeatable, idempotent demo data for portfolio environments
- 🧪 Testing business-critical scenarios and checking code quality with Ruff
- 🚀 Preparing static assets and runtime settings for production deployment

---

## 🗺️ Roadmap

- [x] Inventory Dashboard and stock tracking
- [x] Cozy Bookstore UI and demo book covers
- [x] Repeatable demo-data management command
- [x] 81 passing Django tests (last verified local run)
- [ ] Complete public deployment and HTTPS verification
- [ ] Add real application screenshots and live-demo link
- [ ] Final portfolio and documentation review

---

## 📄 License

This project is distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## 📫 Contact

**Eli Arnautska**

- GitHub: [@EliArn99](https://github.com/EliArn99)
- Repository: [Smart_Inventory_Store](https://github.com/EliArn99/Smart_Inventory_Store)
