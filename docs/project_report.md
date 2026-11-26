# PROJECT EVALUATION REPORT
## INT253 — Web Development in Python using Django

---

### Project Metadata & Team Details

| Roll No | Full Name | Registration No | Assigned Project Title | Theme | Project Idea |
|:---:|:---|:---:|:---|:---:|:---|
| **45** | **Suhaib Shakeel** | **12303491** | Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal | Smart Education | Knowledge repository and outreach/media portal |
| **46** | **Juber Al Mahin** | **12304924** | Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal | Smart Education | Knowledge repository and outreach/media portal |
| **47** | **Vivek Kumar** | **12304994** | Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal | Smart Education | Knowledge repository and outreach/media portal |
| **49** | **Rupesh Pradhan** | **12306080** | Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal | Smart Education | Knowledge repository and outreach/media portal |

- **Course:** INT253 (Web Development in Python using Django)
- **Framework:** Django 6.0 / Python 3.14
- **Database:** SQLite3 (`db.sqlite3` via Django ORM)
- **Architecture:** Model-View-Template (MVT)
- **Local Application URL:** `http://127.0.0.1:8000/`

---

## 1. Executive Summary & Purpose

The **Integrated Polar Science Outreach, Knowledge Repository and Media Dissemination Portal (`polar_portal`)** is an institutional web platform designed to solve the critical problem of scientific data fragmentation in polar cryosphere research. 

Scientific studies across the Arctic and Antarctic (glaciology, ice shelf melting dynamics, polar amplification, and Southern Ocean marine biology) are often locked in private databases or scattered across independent servers. At the same time, university educators, students, and science communicators lack authenticated, pedagogical learning materials.

### Core Objectives:
1. **Centralized Scientific Repository:** Organize, catalog, and index peer-reviewed polar research publications with DOI links, keyword searches, and downloadable PDF research documentation.
2. **Smart Educational Modules:** Bridge complex cryospheric mechanisms (e.g., ice-albedo feedback, thermohaline circulation) into tiered educational articles and university curricula graded by difficulty (*Beginner*, *Intermediate*, *Advanced*).
3. **Multimedia Knowledge Library:** Curate authentic Arctic and Antarctic photographic records, iceberg calving time-lapses, underwater ROV deep-sea surveys, and expedition documentaries.
4. **Public Outreach & Symposia Calendar:** Schedule, publicize, and track registrations for international polar science webinars, glaciological remote sensing workshops, and public climate exhibitions.
5. **Editorial Review Pipeline:** Implement strict role-based access control (RBAC) ensuring submitted content from contributors defaults to "Draft" until verified and published by an administrator.

---

## 2. System Architecture & Apps Breakdown

```mermaid
graph TD
    User([Portal Visitor / Researcher]) <--> Web[Django Web Server :8000]
    Web <--> Base[base.html DTL Design System]
    
    subgraph Django Applications
        Repo[repository App<br/>Research & Categories]
        Edu[education App<br/>Learning Resources]
        Media[media_library App<br/>Multimedia & Streaming]
        Outreach[outreach App<br/>Events & Webinars]
        Auth[accounts App<br/>Authentication & Profiles]
    end
    
    Web <--> Repo
    Web <--> Edu
    Web <--> Media
    Web <--> Outreach
    Web <--> Auth
    
    Repo <--> DB[(SQLite Database<br/>Django ORM)]
    Edu <--> DB
    Media <--> DB
    Outreach <--> DB
    Auth <--> DB
    
    Admin([Django Admin Console<br/>/admin/]) <--> DB
```

### Application Functions:
- **`repository`**: Reusable `Category` model (with `on_delete=models.PROTECT`), `ResearchPaper` model with draft/published state, complex `Q` object search, and browser cookie remembering.
- **`education`**: `EducationalResource` model implementing predefined `TextChoices` (`resource_type`, `difficulty_level`), category filtering, and pedagogical views.
- **`media_library`**: `MediaItem` model with custom `clean()` validation ensuring either a valid media URL or uploaded media file is supplied.
- **`outreach`**: `OutreachEvent` model with datetime sorting, status flags, venue details, and registration links.
- **`accounts`**: Django built-in authentication, contributor profile view, login/logout workflows, and group permissions (`Contributor`, `Editor`).

---

## 3. Visual Gallery & Live Page Walkthrough

All project screenshots are stored inside the project folder at `docs/report_images/`:

### A. The Landing Page (Institutional Homepage)
The landing page serves as the visual centerpiece. It introduces the portal with an atmospheric polar gradient hero section, an editorial 2-column introduction, four distinct domain cards, and a subtle dynamic statistics band.

![Landing Page Screenshot](report_images/home.png)

---

### B. Scientific Research Repository (`/repository/`)
Formatted like an open-access scientific journal repository with multi-field keyword search, category filtering, cookie memory preferences, and publication cards showing lead authors, dates, and abstracts.

![Research Repository Screenshot](report_images/research.png)

---

### C. Educational Knowledge Resources (`/education/`)
Designed for pedagogical dissemination. Materials are filterable by both subject category and pedagogical difficulty level (*Beginner*, *Intermediate*, *Advanced*).

![Educational Resources Screenshot](report_images/education.png)

---

### D. Polar Multimedia Library (`/media/`)
Curates photography, videos, and expedition documentaries with format tags, descriptions, external stream access, and file downloads.

![Media Library Screenshot](report_images/media.png)

---

### E. Science Outreach & Events (`/outreach/`)
Organized chronologically in clean event cards showing scheduled dates, times (UTC), physical/online venues, host organizations, and registration links.

![Outreach Events Screenshot](report_images/outreach.png)

---

### F. Django Admin Management Interface (`/admin/`)
The primary content management interface for lead administrators to moderate drafts, edit categories, and assign user permissions.

![Admin Console Screenshot](report_images/admin_login.png)

---

## 4. Key Academic Concepts Demonstrated (INT253 Syllabus)

1. **Django MVT Architecture:** Complete separation of database logic (`models.py`), request processing (`views.py`), and presentation (`templates/`).
2. **Django ORM & Relationships:** Multi-table relational queries, cross-model `ForeignKey` constraints with `on_delete=models.PROTECT`, choice fields (`TextChoices`), and complex querying via `Q(title__icontains=query) | Q(author__icontains=query)`.
3. **Django ModelForms & Validation:** Server-side sanitization, custom field validation (`clean_title()`), form widget customization, CSRF protection (`{% csrf_token %}`), and the POST-Redirect-GET pattern.
4. **Authentication & Role-Based Permissions:** Built-in Django auth system, `@login_required` decorators, custom contributor profile views, and draft isolation (preventing public users from viewing unpublished drafts).
5. **Session & Cookie Handling:** Authentication session persistence combined with client-side preference cookies remembering a user's selected research discipline.
6. **Automated Testing Suite:** 20 test cases written using `unittest` and Django `TestCase` testing model relationships, view status codes, search filters, draft isolation, and form validation with a **100% pass rate**.

---

## 5. System Access Credentials for Teacher Evaluation

| Role | Username | Password | Purpose |
|:---|:---:|:---:|:---|
| **Lead Administrator (Superuser)** | `admin` | `admin123` | Full access to `/admin/` to approve drafts, edit records, and manage users. |
| **Scientific Contributor** | `researcher1` | `polar123` | Can log in to submit research papers, educational guides, and outreach events. |
