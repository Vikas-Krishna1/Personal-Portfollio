# Vikas Krishna — Engineering Portfolio

A personal engineering portfolio built with Django to showcase software projects, aerospace concepts, systems engineering work, technical experience, and professional development.

The application combines a custom editorial-style frontend with a database-driven backend, allowing portfolio content to be managed through Django Admin.

**Live Website:** https://personal-portfollio-9tfl.onrender.com  
**Repository:** https://github.com/Vikas-Krishna1/Personal-Portfollio

---

## Overview

This portfolio presents work at the intersection of software, hardware, and systems engineering.

It is designed to communicate not only what I have built, but also the engineering decisions, technical approaches, and systems behind each project.

The application uses Django's model-view-template architecture, PostgreSQL for production data, Cloudinary for uploaded media, and custom HTML, CSS, and JavaScript for the frontend.

## Features

### Portfolio Homepage

- Editorial-style hero section with portrait and introduction.
- Selected projects showcase.
- Education and academic background.
- Professional experience and leadership.
- Certifications and professional development.
- Technical toolkit.
- GitHub contribution activity.
- Contact and professional links.

### Project Management

Projects are stored in the database and managed through Django Admin.

Each project supports:

- Project title, slug, category, and descriptions.
- Role and associated technologies.
- Cover image and additional gallery images.
- GitHub repository and live demonstration links.
- Featured and publication status.
- Project ordering and dates.

### Engineering Case Studies

Individual project pages provide more detailed technical documentation, including:

- Project overview.
- Problem definition.
- Engineering approach.
- System architecture.
- Engineering decisions.
- Results and outcomes.
- Technology stack.
- GitHub language distribution.
- Visual project documentation.

### Professional Background

Education, experience, and certifications are database-managed records.

Published records appear automatically on the homepage, with credential links available for certifications when provided.

### Infrastructure

- Django Admin content management.
- SQLite for local development.
- PostgreSQL for production.
- Cloudinary-backed uploaded media.
- WhiteNoise for production static-file serving.
- Environment-based configuration.
- Gunicorn application server.

---

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML5, CSS3, JavaScript |
| UI | Custom responsive styling, Bootstrap compatibility |
| Database | SQLite, PostgreSQL |
| Media Storage | Cloudinary |
| Static Files | WhiteNoise |
| Application Server | Gunicorn |
| Deployment | Render |
| Version Control | Git, GitHub |

---

## Application Architecture

The application follows the Django Model-View-Template architecture.

```text
                    Visitor
                       |
                       v
                Django Application
                       |
             +---------+---------+
             |                   |
             v                   v
         Homepage           Project Detail
             |                   |
       +-----+------+------------+
       |     |      |            |
       v     v      v            v
    Project Experience Education Certification
       |
       +---- Technology
       |
       +---- ProjectImage
             |
             v
       PostgreSQL / SQLite

       Uploaded Media
             |
             v
          Cloudinary

       Static Assets
             |
             v
          WhiteNoise
```

## Data Models

| Model | Purpose |
|---|---|
| `Project` | Stores project descriptions, categories, roles, links, and case-study information. |
| `Technology` | Organizes technologies by category and associates them with projects. |
| `ProjectImage` | Stores project gallery images and captions. |
| `Experience` | Stores professional experience and leadership records. |
| `Education` | Stores academic history and education details. |
| `Certification` | Stores credentials, issuers, issue dates, and verification links. |

Content visibility is controlled through publication fields, allowing records to be prepared before being displayed publicly.

---

## Project Structure

```text
Personal-Portfollio/
│
├── manage.py
├── build.sh
├── requirements.txt
├── requirements-render.txt
│
├── personal_portfollio/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── portfollio/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   │
│   ├── templates/
│   │   └── portfollio/
│   │       ├── base.html
│   │       ├── home.html
│   │       └── detail.html
│   │
│   └── static/
│       └── portfollio/
│           ├── css/
│           ├── js/
│           └── images/
│
└── staticfiles/
```

---

## Local Development

### Requirements

- Python 3.10 or newer.
- Git.
- pip.

### 1. Clone the repository

```bash
git clone https://github.com/Vikas-Krishna1/Personal-Portfollio.git

cd Personal-Portfollio
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements-render.txt
```

### 4. Configure environment variables

Create a local environment file at:

```text
personal_portfollio/.env
```

For local development, configure:

```env
DEBUG=True
SECRET_KEY=your-local-development-secret
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=sqlite
```

Keep credentials and secrets out of version control.

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Django Admin:

```text
http://127.0.0.1:8000/admin/
```

---

## Application Routes

| Route | Description |
|---|---|
| `/` | Main portfolio homepage |
| `/projects/<slug>/` | Individual project case study |
| `/admin/` | Django administration |

---

## Content Management

Portfolio content is managed through Django Admin.

Administrators can create, edit, publish, and organize:

- Projects and technologies.
- Project images and galleries.
- Professional experience.
- Education records.
- Certifications.

This separates portfolio content from presentation code and makes routine content updates easier.

---

## Production Deployment

The application is deployed on Render.

### Build Command

```bash
bash build.sh
```

The build script:

1. Installs dependencies from `requirements-render.txt`.
2. Collects static files.
3. Applies database migrations.

### Start Command

```bash
gunicorn personal_portfollio.wsgi:application --bind 0.0.0.0:$PORT
```

### Production Infrastructure

| Service | Responsibility |
|---|---|
| Render | Django application hosting |
| Neon PostgreSQL | Production relational database |
| Cloudinary | Uploaded project and portfolio media |
| WhiteNoise | Static-file serving |
| Gunicorn | WSGI application server |

Production configuration is supplied through environment variables.

Never commit production credentials, database passwords, API keys, or Django secret keys.

---

## Engineering Focus

This project demonstrates practical experience with:

- Django application architecture and server-side rendering.
- Relational database modeling and migrations.
- Database-driven content management.
- PostgreSQL integration.
- Cloud-based media storage.
- Responsive frontend development.
- Dynamic template rendering.
- Production static-file management.
- Environment-based application configuration.
- Deployment and hosting on Render.

---

## Future Improvements

Potential engineering improvements include:

- Automated tests for models, views, and application routes.
- Accessibility and responsive-navigation refinements.
- Improved deployment verification and monitoring.
- Additional performance and security checks.

---

## Author

**Vikas Krishna**

- GitHub: https://github.com/Vikas-Krishna1
- LinkedIn: https://www.linkedin.com/in/vikas-krishna-9b5b862a5/
- Portfolio: https://personal-portfollio-9tfl.onrender.com

---

*Built to document engineering work across software, hardware, and integrated systems.*
