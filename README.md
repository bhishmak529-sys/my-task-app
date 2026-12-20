<div align="center">

# TaskPro Elite

**Real-Time Agile Kanban Workspace, Team Collaboration & Gamified Productivity Platform**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-TaskPro%20Elite-A0785D?style=for-the-badge&logo=render&logoColor=white)](https://my-task-app-hens.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-SocketIO-5E716A?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Security](https://img.shields.io/badge/Security-CSRF%20%2B%20OAuth%202.0-1F7A5A?style=for-the-badge&logo=shield&logoColor=white)](#security-architecture)

<br />

<a href="https://my-task-app-hens.onrender.com">
  <img src="screenshots/board-preview.png" alt="TaskPro Elite Workspace Preview" width="100%" />
</a>

<p>
  <a href="https://my-task-app-hens.onrender.com"><strong>Open Live Application &rarr;</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#core-features">Features</a>
  &nbsp;&middot;&nbsp;
  <a href="#system-architecture">Architecture</a>
  &nbsp;&middot;&nbsp;
  <a href="#local-development-setup">Local Setup</a>
  &nbsp;&middot;&nbsp;
  <a href="#deployment-on-render">Deployment</a>
</p>

</div>

---

## Overview

**TaskPro Elite** is a full-stack task management and team collaboration platform built with **Flask**, **SQLAlchemy**, and **Flask-SocketIO**. Designed for students, developers, and small teams, it brings together a zero-reload Kanban board, private WebSocket rooms for real-time collaboration, streak-based productivity analytics, and an opt-in Top 10 XP Leaderboard—all inside a clean, dual-theme (Light & Dark) interface.

---

## Live Demo

- **Production URL:** [https://my-task-app-hens.onrender.com](https://my-task-app-hens.onrender.com)
- **Sign-In Options:** Email/Password registration or one-click **Google OAuth 2.0**

> **Note:** On Render's free tier, the server may take 30–50 seconds to wake up on the first visit after inactivity.

---

## Core Features

### 1. Zero-Reload Kanban Workspace
- **4-Stage Workflow:** Organize tasks across **Backlog**, **To Do**, **In Progress**, and **Done** using smooth drag-and-drop (`SortableJS`) or mobile-friendly quick-move buttons.
- **Instant Live Sync:** Moving a card updates the completion progress bar, column counters, XP score, and rank badge in place without reloading the page.
- **Automatic Urgency Sorting:** Overdue tasks float automatically to the top with high-visibility warning indicators.
- **Live Search & Multi-Filtering:** Filter cards instantaneously by keyword, Category (`Personal`, `Work`, `Urgent`), or Priority (`High`, `Medium`, `Low`).

### 2. Deep Task Architecture
- **Detailed Descriptions & Sub-Tasks:** Attach long-form notes and interactive checklists to every card.
- **Multi-File Attachments & Lightbox:** Upload up to **5 MB** per request (`PNG`, `JPG`, `JPEG`, `GIF`, `WEBP`, `PDF`, `TXT`, `DOCX`) with a horizontal gallery and full-screen image viewer.
- **Audit Trail:** Track your latest 20 workspace actions with IST timestamps inside the Activity Log modal.

### 3. Real-Time Collaboration & Live Chat
- **Per-Task Sharing:** Share individual tasks with registered teammates by username or email—triggering both a live WebSocket toast notification and an automated email alert.
- **Role-Based Permissions:** Collaborators can edit details, move cards, manage sub-tasks, upload files, and chat, while destructive actions (task deletion and collaborator management) remain strictly locked to the task owner.
- **Dedicated Live Chat Rooms:** Discuss tasks inside the inline modal discussion feed or open the full-screen real-time chat room (`/chat/<task_id>`).

### 4. Gamification & Opt-In Top 10 Leaderboard
- **Dynamic XP Engine:** Earn **+10 XP** whenever a task reaches **Done** (and automatically reverse **-10 XP** if moved back to prevent score inflation).
- **Privacy-First Top 10 Leaderboard:** Users explicitly opt in before appearing on the global Top 10 ranking and can opt out at any time with one click.

| Rank Tier | XP Required | Milestone |
| :--- | :--- | :--- |
| **Novice** | `0 – 49 XP` | Starting tier for new workspaces |
| **Apprentice** | `50 – 149 XP` | 5+ completed tasks |
| **Pro** | `150 – 299 XP` | 15+ completed tasks |
| **Elite** | `300 – 499 XP` | 30+ completed tasks |
| **Legend** | `500+ XP` | Peak productivity tier |

### 5. Analytics, Calendar & Automated Reports
- **120-Day Activity Heatmap:** GitHub-style consistency matrix tracking **Current Streak**, **Longest Streak**, and **Total Active Days**.
- **Interactive Charts (`Chart.js`):** Real-time Status Donut, Priority Bar, and Category Pie charts.
- **FullCalendar Schedule View:** Month, Week, and List views with color-coded deadlines (`Green` = Done, `Red` = High Priority, `Indigo` = Standard).
- **One-Click Exports:** Download structured **CSV backups** (`TaskPro_Elite_Backup.csv`) or print-ready **PDF board reports** (`TaskPro_Report.pdf`).
- **8:00 AM Daily Email Briefing:** Automated `APScheduler` job sends a morning agenda of tasks due today to users with valid email addresses.

---

## System Architecture

```mermaid
flowchart LR
    Client["Browser Client<br/>HTML / CSS / JS / SortableJS / Chart.js"]
    Socket["Socket.IO Client<br/>Private Room: user_&lt;id&gt;"]

    subgraph Backend["Flask Application (Eventlet WSGI)"]
        Auth["Flask-Login &amp; Authlib<br/>Google OAuth 2.0"]
        Security["Flask-WTF CSRF &amp;<br/>Security Headers"]
        Routes["REST Routes &amp; Board APIs"]
        RT["Flask-SocketIO Server"]
        Cron["APScheduler<br/>08:00 AM IST Briefing"]
    end

    DB[("SQLite / PostgreSQL<br/>SQLAlchemy ORM")]
    SMTP["Gmail SMTP<br/>Share Alerts &amp; Briefings"]

    Client -- "HTTPS + X-CSRFToken" --> Security --> Routes
    Client -- "OAuth / Session" --> Auth --> DB
    Routes --> DB
    Routes --> RT
    Socket <-- "Scoped Real-Time Events" --> RT
    Cron --> DB
    Cron --> SMTP
    Routes -- "Background Task" --> SMTP
```

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.10+, Flask, Flask-SQLAlchemy, Flask-Login, Eventlet |
| **Real-Time & Scheduling** | Flask-SocketIO (WebSockets), APScheduler |
| **Security & Auth** | Flask-WTF (CSRF), Werkzeug (`pbkdf2:sha256`), Authlib (Google OAuth 2.0), ProxyFix |
| **Frontend** | Jinja2, Vanilla JavaScript, CSS Custom Properties (Light/Dark Sync) |
| **UI Libraries** | SortableJS, FullCalendar v6, Chart.js, Canvas Confetti |
| **Reporting & Email** | FPDF (`export/pdf`), Python `csv`, `smtplib` (Gmail TLS) |
| **Database & Hosting** | SQLite (Local) / PostgreSQL (Production), Render |

---

## Security Architecture

- **CSRF Protection:** All `POST` forms and JSON `fetch()` endpoints enforce server-side `Flask-WTF` CSRF tokens (`csrf_token` & `X-CSRFToken`).
- **XSS Mitigation:** Client-side rendering of user comments, sub-tasks, collaborator names, and leaderboard entries passes through strict HTML escaping (`escapeHTML`).
- **Scoped WebSocket Rooms:** Real-time board updates and chat broadcasts emit exclusively to private per-user rooms (`user_<id>`) for the task owner and invited collaborators.
- **Hardened Cookies & Headers:** `HttpOnly`, `SameSite=Lax`, production `Secure` cookies, plus `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, and `Referrer-Policy`.
- **Safe File Handling:** Strict filename sanitization (`secure_filename`), extension allowlist, and a `5 MB` upload cap (`MAX_CONTENT_LENGTH`).

---

## Project Structure

```text
myTaskapp/
├── app.py                   # Core Flask server, models, APIs, Socket.IO & scheduler
├── requirements.txt         # Python dependencies
├── .gitignore               # Excludes .env, venv, local DBs & uploads
├── screenshots/
│   └── board-preview.png    # Workspace preview image for README
├── static/
│   ├── style.css            # Base stylesheet
│   └── uploads/             # Uploaded profile pictures & task attachments
└── templates/
    ├── index.html           # Main Kanban board, modals & Leaderboard UI
    ├── dashboard.html       # 120-day heatmap & Chart.js analytics
    ├── calendar.html        # FullCalendar schedule view
    ├── chat.html            # Full-screen WebSocket task chat room
    ├── edit.html            # Dedicated task editor & attachment manager
    ├── login.html           # Split-screen authentication & Google OAuth
    ├── register.html        # Account creation page
    ├── security.html        # Password management page
    ├── about.html           # Interactive platform documentation
    ├── analytics.html       # Supplemental analytics view
    └── base.html            # Shared alert layout
```

---

## Local Development Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create & Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:

```env
FLASK_SECRET_KEY=replace-with-a-strong-random-secret
DATABASE_URL=sqlite:///taskpro_live_production.db

# Optional: Google OAuth 2.0
GOOGLE_ID=your-google-oauth-client-id
GOOGLE_SECRET=your-google-oauth-client-secret

# Optional: Gmail SMTP for Share Alerts & 8:00 AM Briefings
SYSTEM_EMAIL=your-email@gmail.com
SYSTEM_APP_PASSWORD=your-16-char-gmail-app-password
```

### 5. Run the Server
```bash
python app.py
```

The server starts at **`http://127.0.0.1:5000`** (automatically falling back to port `5001` if `5000` is busy).

---

## Key API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/add` | Create a new task in Backlog |
| `POST` | `/update_status` | Move task across columns & return live XP, progress, and counts |
| `POST` | `/delete/<tid>` | Permanently delete a task (owner only) |
| `POST` | `/share_task` | Add collaborator, emit WebSocket toast & send email alert |
| `GET` | `/get_comments/<tid>` | Fetch chronological task discussion messages |
| `POST` | `/add_comment/<tid>` | Post message & broadcast to task participants |
| `GET` | `/api/leaderboard` | Return opt-in status and Top 10 XP rankings |
| `POST` | `/api/leaderboard/toggle` | Join or leave the public Top 10 Leaderboard |
| `GET` | `/api/heatmap_data` | Fetch 120-day completion heatmap & streak metrics |
| `GET` | `/api/calendar_events` | Fetch FullCalendar-formatted due dates |
| `GET` | `/export` & `/export/pdf` | Export board tasks as CSV or PDF |

---

## Deployment on Render

1. Push your repository to GitHub (ensuring `.env`, `venv/`, and `*.db` are excluded via `.gitignore`).
2. Create a new **Web Service** on [Render](https://render.com) connected to your repository.
3. Configure the build and start commands:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --worker-class eventlet -w 1 app:app`
4. Add all environment variables (`FLASK_SECRET_KEY`, `DATABASE_URL`, `GOOGLE_ID`, `GOOGLE_SECRET`, `SYSTEM_EMAIL`, `SYSTEM_APP_PASSWORD`) in the Render dashboard.
5. In Google Cloud Console, add your production OAuth redirect URI:
   ```text
   [https://my-task-app-hens.onrender.com/login/google/authorize](https://my-task-app-hens.onrender.com/login/google/authorize)
   ```

---

## License

This project is open-source and available under the **MIT License**.
