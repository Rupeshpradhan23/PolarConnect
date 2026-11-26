# Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal

**Theme:** Smart Education  
**Course Code:** INT253 Web Development in Python using Django  
**Project Idea:** Centralized Knowledge Repository and Outreach/Media Portal  

---

## 1. Project Overview & Objective

The **Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal (`polar_portal`)** is a Django web application dedicated to polar science, climate dynamics, cryosphere monitoring (Arctic and Antarctic glaciers, ice sheets, sea ice), marine biodiversity, and scientific expeditions.

### Key Objectives:
- Provide a centralized research repository for scientific publications, expedition logs, and documentation.
- Deliver interactive learning articles, guides, and curriculum resources for educators and students.
- Curate high-resolution polar media records (imagery, documentaries, video streams, audio records).
- Manage and schedule international webinars, research workshops, and public polar science exhibitions.
- Demonstrate backend Django architecture adhering strictly to syllabus concepts (Django ORM, Forms/ModelForms, DTL, Django Admin, built-in Authentication, Session Management, Cookies, and automated unit testing).

---

## 2. Technology Stack

- **Backend:** Python 3.14 / 3.12+ & Django 6.0 / 5.1+
- **Database:** SQLite3 (`db.sqlite3` with Django ORM)
- **Forms & Validation:** Django ModelForms with server-side validation & CSRF tokens
- **Template Engine:** Django Template Language (DTL) with template inheritance (`base.html`)
- **Administration:** Django Admin Panel with customized `ModelAdmin`
- **Authentication & Authorization:** Django built-in auth, Django Groups (`Contributor`, `Editor`), and permission gates
- **State Management:** Django session middleware and cookie demonstration (remembering preferred categories)
- **Automated Testing:** Python's built-in `unittest` runner via Django `manage.py test`

---

## 3. Project Architecture & Apps

The project is structured into 5 modular Django applications:

```text
Polar_Portal/
│
├── manage.py                          # Django management script
├── requirements.txt                   # Dependency definitions
├── db.sqlite3                         # SQLite database file
├── README.md                          # Comprehensive documentation
│
├── polar_portal/                      # Root project configuration
│   ├── __init__.py
│   ├── settings.py                    # Config, installed apps, media/static settings
│   ├── urls.py                        # Root URL routing & media route integration
│   ├── views.py                       # Portal home view with aggregated stats
│   ├── wsgi.py
│   └── asgi.py
│
├── repository/                        # App A: Research & Documentation
│   ├── models.py                      # Category & ResearchPaper models
│   ├── admin.py                       # CategoryAdmin & ResearchPaperAdmin
│   ├── forms.py                       # ResearchPaperForm (with validation)
│   ├── views.py                       # research_list, research_detail, submit_research
│   ├── urls.py                        # App URL routes with 'repository' namespace
│   ├── tests.py                       # Automated test suite for repository
│   └── management/commands/           # Management command to load realistic sample data
│       └── load_polar_sample_data.py
│
├── education/                         # App B: Educational Resources
│   ├── models.py                      # EducationalResource model (difficulty, type)
│   ├── admin.py                       # EducationalResourceAdmin
│   ├── forms.py                       # EducationalResourceForm
│   ├── views.py                       # resource_list, resource_detail, submit_resource
│   ├── urls.py                        # App URL routes with 'education' namespace
│   └── tests.py                       # Automated test suite for education
│
├── media_library/                     # App C: Polar Multimedia
│   ├── models.py                      # MediaItem model (type, URL/file validation)
│   ├── admin.py                       # MediaItemAdmin
│   ├── views.py                       # media_list with filtering
│   └── urls.py                        # App URL routes with 'media_library' namespace
│
├── outreach/                          # App D: Science Events & Webinars
│   ├── models.py                      # OutreachEvent model (event types, status)
│   ├── admin.py                       # OutreachEventAdmin
│   ├── forms.py                       # OutreachEventForm
│   ├── views.py                       # event_list, event_detail, submit_event
│   ├── urls.py                        # App URL routes with 'outreach' namespace
│   └── tests.py                       # Automated test suite for outreach
│
├── accounts/                          # App E: Authentication & Permissions
│   ├── views.py                       # user_login, user_logout, user_profile
│   ├── urls.py                        # Authentication URL routing
│   └── tests.py                       # Authentication, session & profile tests
│
├── templates/                         # DTL HTML Templates
│   ├── base.html                      # Core layout, navigation, and messages
│   ├── home.html                      # Portal homepage with live counts & highlights
│   ├── accounts/
│   │   ├── login.html                 # Login form
│   │   └── profile.html               # Contributor profile & submission history
│   ├── repository/
│   │   ├── research_list.html         # Research papers listing + search + cookie filter
│   │   ├── research_detail.html       # Individual paper view
│   │   ├── research_form.html         # Submission form for papers
│   │   └── unauthorized_draft.html    # 403 guard for draft papers
│   ├── education/
│   │   ├── resource_list.html         # Educational resources listing + filters
│   │   ├── resource_detail.html       # Resource content view
│   │   ├── resource_form.html         # Submission form for educational materials
│   │   └── unauthorized_draft.html    # 403 guard for draft resources
│   ├── media_library/
│   │   └── media_list.html            # Media library list + type/category filters
│   └── outreach/
│       ├── event_list.html            # Event list + status filter
│       ├── event_detail.html          # Event details & registration link
│       ├── event_form.html            # Submission form for events
│       └── unauthorized_draft.html    # 403 guard for draft events
│
├── static/                            # Static asset directory
└── media/                             # Upload directory (documents, media files)
```

---

## 4. Database Models & Schema

1. **`repository.Category`**:
   - `name` (CharField, unique)
   - `slug` (SlugField, auto-slugified from name)
   - `description` (TextField)
   - `created_at` (DateTimeField)
   - *Note:* Shared across research, education, and media models via `on_delete=models.PROTECT` to prevent accidental orphaned deletion.

2. **`repository.ResearchPaper`**:
   - `title`, `abstract`, `author`, `publication_date`, `keywords`, `source_url`
   - `category` (ForeignKey -> `Category`, `PROTECT`)
   - `document` (FileField -> `research_documents/`)
   - `status` (Choices: `Draft`, `Published`)
   - `created_at`, `updated_at`

3. **`education.EducationalResource`**:
   - `title`, `content`, `author`
   - `category` (ForeignKey -> `Category`, `PROTECT`)
   - `resource_type` (Choices: `Article`, `Learning Material`, `Guide`, `Infographic`, `Curriculum`)
   - `difficulty_level` (Choices: `Beginner`, `Intermediate`, `Advanced`)
   - `status` (Choices: `Draft`, `Published`)
   - `created_at`, `updated_at`

4. **`media_library.MediaItem`**:
   - `title`, `description`, `source`
   - `category` (ForeignKey -> `Category`, `PROTECT`)
   - `media_type` (Choices: `Image`, `Video`, `Audio`, `Documentary`)
   - `media_url` (URLField) & `media_file` (FileField -> `media_uploads/`)
   - *Model Validation:* Ensures either `media_url` or `media_file` is provided.
   - `status` (Choices: `Draft`, `Published`)

5. **`outreach.OutreachEvent`**:
   - `title`, `description`, `location`, `organizer`, `registration_url`
   - `event_type` (Choices: `Workshop`, `Webinar`, `Campaign`, `Exhibition`, `Other`)
   - `event_date` (DateTimeField)
   - `status` (Choices: `Draft`, `Published`, `Completed`)

---

## 5. Setup & Installation Instructions (Windows PowerShell)

Open PowerShell in the project directory (`e:\Polar_Portal`):

### Step 1: Create and Activate Virtual Environment (Optional / Recommended)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Run Database Migrations
```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Populate Realistic Sample Data & Groups
Populate realistic polar scientific papers, educational articles, multimedia records, outreach events, and initial auth groups:
```powershell
python manage.py load_polar_sample_data
```

### Step 5: Create a Superuser / Admin Account
Create your personal administrator account:
```powershell
python manage.py createsuperuser
```
*(Enter your chosen username, email, and password when prompted).*

### Step 6: Start the Development Server
```powershell
python manage.py runserver
```
The server will start at: `http://127.0.0.1:8000/`

---

## 6. Access URLs

| Section | URL Route | Description |
|---|---|---|
| **Home Page** | `http://127.0.0.1:8000/` | Aggregated statistics, latest research, media, and upcoming events |
| **Django Admin** | `http://127.0.0.1:8000/admin/` | Content management interface for all models |
| **Research List** | `http://127.0.0.1:8000/repository/` | Published research papers with keyword search and category filtering |
| **Submit Research** | `http://127.0.0.1:8000/repository/submit/` | Form for authenticated users to submit papers (defaults to Draft) |
| **Educational Resources** | `http://127.0.0.1:8000/education/` | Learning materials filterable by category and difficulty level |
| **Submit Resource** | `http://127.0.0.1:8000/education/submit/` | Form to contribute educational guides or articles |
| **Media Library** | `http://127.0.0.1:8000/media/` | Multimedia items filterable by media type and category |
| **Outreach Events** | `http://127.0.0.1:8000/outreach/` | Upcoming webinars, workshops, and exhibitions |
| **Submit Event** | `http://127.0.0.1:8000/outreach/submit/` | Form to submit events |
| **Login** | `http://127.0.0.1:8000/accounts/login/` | Django authentication login |
| **Profile** | `http://127.0.0.1:8000/accounts/profile/` | Contributor dashboard showing their submitted records |
| **Logout** | `http://127.0.0.1:8000/accounts/logout/` | Sign out endpoint |

---

## 7. Role-Based Access Control & Permissions

The project implements two primary tiers using Django's built-in authentication:
1. **Administrators (Superuser / Staff):**
   - Full access via `/admin/`.
   - Ability to approve, publish, edit, or delete any record.
   - User and group permission management.
2. **Contributors (Authenticated Users):**
   - Can submit new research papers, educational guides, and events via public submission forms.
   - **Protection Rule:** Submissions from non-staff users automatically default to `Draft` status. Drafts cannot be viewed by unauthenticated users (returns a 403 status).
   - Only staff or users with explicit `change` permissions can set status to `Published`.

---

## 8. Running Automated Tests

Run the full Django test suite covering models, views, forms, permissions, cookies, search, and status codes:

```powershell
python manage.py test
```

### Test Suite Summary:
- **Repository Tests (11 tests):** Category creation & auto-slugs, string representations, published paper list visibility, draft isolation, keyword search (with empty match handling), category filtering, detail view 404 handling, login redirects for submissions, draft default status verification, invalid form validation, and category cookie remembering.
- **Education Tests (4 tests):** Published vs draft resource filtering, difficulty level filtering, resource detail rendering, authenticated form submission.
- **Outreach Tests (2 tests):** Event list querying, event detail rendering.
- **Accounts & Home Tests (3 tests):** Home aggregated stats, successful login/logout flow, user profile view, invalid credential rejection.

All 20 tests pass with zero errors:
```text
Ran 20 tests in ~13.9s
OK
```

---

## 9. Alignment with INT253 Syllabus Concepts

This project directly demonstrates the core learning outcomes of **INT253 Web Development in Python using Django**:

1. **Django Architecture (MVT):**
   - Clean separation of Models (`models.py`), Views (`views.py`), and Templates (`templates/`).
2. **Django ORM & Relationships:**
   - Single-table queries, cross-model relationships (`ForeignKey` with `PROTECT`), field constraints (`choices`, `unique`, `auto_now_add`), complex querying (`Q` objects for multi-field search).
3. **Django Admin Customization:**
   - Customized `list_display`, `list_filter`, `search_fields`, `date_hierarchy`, `readonly_fields`, `fieldsets`, and prepopulated fields.
4. **Forms & ModelForms:**
   - Server-side data cleaning (`clean_title`, `clean`), input widgets, validation error display, CSRF token security, POST-Redirect-GET pattern.
5. **Django Template Language (DTL):**
   - Template inheritance (`base.html`), template blocks (`{% block %}`), conditional rendering (`{% if %}`), iterative rendering (`{% for %}`), template filters (`truncatewords`, `linebreaks`, `date`), URL reverse resolution (`{% url %}`).
6. **Authentication, Sessions & Cookies:**
   - `login_required` decorators, `AuthenticationForm`, session-based authentication, HTTP request cookies demonstrated via the preferred category filter.
7. **File Handling:**
   - `MEDIA_URL` and `MEDIA_ROOT` configuration for optional PDF research documents and media file uploads.
8. **Automated Unit Testing:**
   - `django.test.TestCase` and `Client` testing response codes, querysets, templates, forms, and permission barriers.
