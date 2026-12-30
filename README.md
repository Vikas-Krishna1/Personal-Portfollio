# Personal Portfolio

A Django-powered personal portfolio website for presenting software projects, technical skills, and professional information. The application provides a centralized place to explore project work, review technical capabilities, and access resume and professional profiles.

**Live Portfolio:** https://personal-portfollio-9tfl.onrender.com  
**GitHub:** https://github.com/Vikas-Krishna1

## Overview

The portfolio is built with Django and combines server-rendered pages with interactive frontend elements. Its homepage introduces the developer, presents technical skills through visual indicators and charts, displays GitHub activity, and dynamically lists projects stored in the application's database.

Visitors can open individual project pages to read descriptions, view project images, and follow external project links.

## Features

- **Personal landing page:** Animated introduction and developer overview.
- **Technical skills:** Visual skill indicators covering programming languages, frameworks, and databases.
- **Interactive visualizations:** Chart.js charts for languages, frameworks, and development tools.
- **GitHub activity:** Embedded GitHub contribution chart.
- **Dynamic project gallery:** Project cards populated from Django database records.
- **Project detail pages:** Dedicated pages with project descriptions, images, and external links.
- **Resume access:** Direct access to the portfolio resume.
- **Professional links:** GitHub and LinkedIn profile links.
- **Responsive styling:** Bootstrap-based layout with custom styling and interactive visual effects.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| UI Framework | Bootstrap 5 |
| Data Visualization | Chart.js |
| Animations | Typed.js, CSS transitions |
| Database | SQLite |
| Image Handling | Pillow, Django ImageField |
| Static File Serving | WhiteNoise |
| Deployment | Render, Gunicorn |

## Application Architecture

The application follows a Django model-view-template architecture.

```text
                  Visitor
                     |
                     v
             Django Application
                     |
          +----------+----------+
          |                     |
          v                     v
       Homepage            Project Detail
          |                     |
          +----------+----------+
                     |
                     v
              Project Model
                     |
                     v
                  SQLite
                     |
                     v
             Project Records
          (title, description,
             image, URL)

       Frontend Presentation
          |
     +----+----------------+
     |         |           |
  Bootstrap  Chart.js   Typed.js
```

## Project Structure

```text
Personal-Portfollio/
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
│   ├── templates/
│   │   └── portfollio/
│   │       ├── base.html
│   │       ├── home.html
│   │       └── detail.html
│   └── static/
│       └── portfollio/
│
├── media/
│   └── portfolio/
│       └── images/
│
└── staticfiles/
```

## Data Model

The portfolio uses a Django `Project` model to store project information.

| Field | Type | Purpose |
|---|---|---|
| `title` | CharField | Project title |
| `description` | TextField | Project description |
| `image` | ImageField | Project image |
| `url` | URLField | Optional external project link |

This allows project information to be retrieved dynamically instead of hardcoding individual project cards into the homepage.

## Local Development

### 1. Clone the repository

```bash
git clone https://github.com/Vikas-Krishna1/Personal-Portfollio.git
cd Personal-Portfollio
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements-render.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

## Application Routes

| Route | Description |
|---|---|
| `/` | Portfolio homepage |
| `/project/<id>` | Individual project detail page |
| `/admin/` | Django administration route |

## Deployment

The repository includes a `build.sh` script for deployment preparation.

The build script performs the following operations:

1. Installs the deployment dependencies.
2. Collects static files using Django.
3. Applies database migrations.

The configured deployment stack uses Render, Gunicorn, and WhiteNoise.

**Build command:**

```bash
bash build.sh
```

**Start command:**

```bash
gunicorn personal_portfollio.wsgi:application
```

Production deployment should use environment-based configuration for Django's secret key, debug mode, and allowed hosts.

## Engineering Focus

This project demonstrates practical experience with:

- Building server-rendered web applications using Django.
- Designing reusable templates and structured page layouts.
- Modeling and retrieving database-backed content.
- Integrating JavaScript libraries into Django templates.
- Displaying interactive technical skill visualizations.
- Managing static assets and uploaded media.
- Preparing a Python application for cloud deployment.

## Future Improvements

- Add automated tests for homepage and project-detail functionality.
- Improve production configuration and deployment security.
- Add persistent media storage for uploaded project images.
- Improve accessibility and mobile navigation.
- Add project filtering and categorization.
- Add automated deployment checks.

## Author

**Vikas Krishna**

- GitHub: https://github.com/Vikas-Krishna1
- LinkedIn: https://www.linkedin.com/in/vikas-krishna-9b5b862a5/

---

*Built as a personal portfolio project to showcase software development work, technical skills, and professional experience.*
