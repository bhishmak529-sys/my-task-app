<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:5E716A,55:7A857C,100:A0785D&height=210&section=header&text=TaskPro%20Elite&fontSize=54&fontColor=FFFFFF&fontAlignY=38&desc=Real-Time%20Kanban%20Workspace%20%E2%80%A2%20Team%20Collaboration%20%E2%80%A2%20XP%20Leaderboard&descAlignY=60&descSize=16&animation=fadeIn" alt="TaskPro Elite Banner" />

<a href="https://my-task-app-hens.onrender.com">
  <img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=18&duration=3200&pause=1000&color=A0785D&center=true&vCenter=true&width=720&lines=Zero-Reload+Kanban+Board+with+Live+WebSocket+Sync;Private+Per-User+Rooms+%2B+Real-Time+Task+Chat;120-Day+Streak+Heatmap+%26+Opt-In+Top+10+XP+Leaderboard;Production-Hardened+Flask+App+with+CSRF+%26+Google+OAuth+2.0" alt="TaskPro Elite Highlights" />
</a>

<br />

[![Live Website](https://img.shields.io/badge/LIVE%20DEMO-my--task--app--hens.onrender.com-A0785D?style=for-the-badge&logo=render&logoColor=white)](https://my-task-app-hens.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-SocketIO-5E716A?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Security](https://img.shields.io/badge/Security-CSRF%20%7C%20XSS%20%7C%20OAuth%202.0-1F7A5A?style=for-the-badge&logo=shield&logoColor=white)](#security--threat-model)
[![License: MIT](https://img.shields.io/badge/License-MIT-BFA054?style=for-the-badge)](#license)

<br />

<p>
  <a href="https://my-task-app-hens.onrender.com"><strong>Launch Live App</strong></a>
  &nbsp;&bull;&nbsp;
  <a href="#visual-tour">Visual Tour</a>
  &nbsp;&bull;&nbsp;
  <a href="#feature-highlights">Features</a>
  &nbsp;&bull;&nbsp;
  <a href="#system-architecture">Architecture</a>
  &nbsp;&bull;&nbsp;
  <a href="#database-schema">Database ERD</a>
  &nbsp;&bull;&nbsp;
  <a href="#api-contract">API Docs</a>
  &nbsp;&bull;&nbsp;
  <a href="#quick-start">Quick Start</a>
</p>

<br />

<a href="https://my-task-app-hens.onrender.com" target="_blank">
  <img src="https://cdn.jsdelivr.net/gh/bhishmak529-sys/my-task-app@main/screenshot/board-preview.png" alt="TaskPro Elite — Main Kanban Workspace" width="100%" />
</a>

<sub><em>TaskPro Elite Workspace — Zero-reload Kanban board, live XP rank badge, quick filtering, and unified Light/Dark theme engine.</em></sub>

</div>

---

> [!IMPORTANT]
> **Live Production Deployment:** Experience the full application at **[https://my-task-app-hens.onrender.com](https://my-task-app-hens.onrender.com)** using email registration or one-click **Google OAuth 2.0**.
> *(Hosted on Render's free tier — initial cold start usually takes roughly 30–50 seconds after periods of inactivity.)*

---

## Why TaskPro Elite?

Most personal to-do apps are either bloated enterprise tools or static CRUD lists that reload on every click. **TaskPro Elite** is engineered to feel instant, collaborative, and motivating:

| Traditional Task Apps | TaskPro Elite |
| :--- | :--- |
| Full-page reloads when dragging or updating cards | **Optimistic zero-reload DOM sync** updates progress bar, XP, badge, and column counts live |
| Broadcasts socket events to all connected clients | **Private per-user Socket.IO rooms** (`user_<id>`) isolate updates strictly to task participants |
| Static chronological task lists | **Urgency scoring engine** automatically surfaces overdue and due-soon tasks to the top |
| Public user lists by default | **Consent-first Top 10 Leaderboard** — users explicitly opt in or leave anytime |
| Isolated task cards | **Task-scoped attachments, checklists, live chat rooms, CSV/PDF reports & daily email briefings** |

---

## Visual Tour

<details open>
<summary><strong>Click to expand / collapse workspace gallery</strong></summary>
<br />

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Agile Kanban &amp; Zero-Reload Board</strong><br /><br />
      <img src="https://cdn.jsdelivr.net/gh/bhishmak529-sys/my-task-app@main/screenshot/board-preview.png" alt="Kanban Board" width="100%" />
      <br /><sub>Drag-and-drop columns, overdue alerts, live search, and instant XP sync</sub>
    </td>
    <td width="50%" align="center">
      <strong>120-Day Heatmap &amp; Analytics Dashboard</strong><br /><br />
      <img src="https://cdn.jsdelivr.net/gh/bhishmak529-sys/my-task-app@main/screenshot/dashboard-preview.png" alt="Analytics Dashboard" width="100%" />
      <br /><sub>GitHub-style streak matrix with Status, Priority, and Category Chart.js graphs</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <strong>Interactive FullCalendar Schedule</strong><br /><br />
      <img src="https://cdn.jsdelivr.net/gh/bhishmak529-sys/my-task-app@main/screenshot/calendar-preview.png" alt="Calendar View" width="100%" />
      <br /><sub>Month, Week &amp; List views with color-coded deadlines</sub>
    </td>
    <td width="50%" align="center">
      <strong>Dedicated Real-Time Task Chat</strong><br /><br />
      <img src="https://cdn.jsdelivr.net/gh/bhishmak529-sys/my-task-app@main/screenshot/chat-preview.png" alt="Real-Time Chat" width="100%" />
      <br /><sub>Private WebSocket chat rooms scoped to task owners and collaborators</sub>
    </td>
  </tr>
</table>

</details>

---

## Feature Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Zero-Reload Kanban Engine</h3>
      <ul>
        <li>4-stage workflow: <code>Backlog</code> &rarr; <code>To Do</code> &rarr; <code>In Progress</code> &rarr; <code>Done</code>.</li>
        <li>Desktop drag-and-drop via <strong>SortableJS</strong> + one-tap mobile move buttons.</li>
        <li>Live DOM updates for board completion %, column counters, and XP rank without refreshing.</li>
        <li>Instant client-side keyword search + server-side Category &amp; Priority filters.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Real-Time Collaboration &amp; Chat</h3>
      <ul>
        <li>Share individual tasks by username or email with instant in-app toast + Gmail SMTP alert.</li>
        <li>Role-based guardrails: collaborators can edit, move, comment &amp; upload, while only owners can delete or revoke access.</li>
        <li>Inline modal discussion feed + dedicated full-screen WebSocket chat room (<code>/chat/&lt;id&gt;</code>).</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Gamification &amp; Top 10 Leaderboard</h3>
      <ul>
        <li>Earn <strong>+10 XP</strong> on moving tasks to <code>Done</code> (auto-reverses <code>-10 XP</code> if moved back).</li>
        <li>5 progression ranks: <code>Novice</code> &rarr; <code>Apprentice</code> &rarr; <code>Pro</code> &rarr; <code>Elite</code> &rarr; <code>Legend</code>.</li>
        <li>Opt-in global <strong>Top 10 Leaderboard</strong> with instant join/leave privacy controls and confetti celebration.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Analytics, Exports &amp; Automation</h3>
      <ul>
        <li>120-day completion heatmap tracking <strong>Current Streak</strong>, <strong>Longest Streak</strong>, and <strong>Active Days</strong>.</li>
        <li>One-click <strong>CSV backup</strong> and print-ready <strong>PDF report</strong> exports.</li>
        <li>Automated <strong>8:00 AM Daily Agenda</strong> emails via <code>APScheduler</code> (matching due dates in IST).</li>
        <li>Multi-file uploads (up to <code>5 MB</code>) with horizontal gallery &amp; full-screen image lightbox.</li>
      </ul>
    </td>
  </tr>
</table>

---

## Gamification & Urgency Engine

### 1. XP Progression & Rank Tiers

| Rank Badge | XP Threshold | Tasks Completed | Unlock Logic |
| :--- | :---: | :---: | :--- |
| **Novice** | `0 – 49 XP` | `0 – 4` | Default tier on account creation |
| **Apprentice** | `50 – 149 XP` | `5 – 14` | Dynamic `@property` computed on `User` |
| **Pro** | `150 – 299 XP` | `15 – 29` | Updates live in header & settings progress bar |
| **Elite** | `300 – 499 XP` | `30 – 49` | Highlighted in Top 10 Leaderboard |
| **Legend** | `500+ XP` | `50+` | Max progress bar milestone (`500 / 500 XP`) |

### 2. Smart Urgency Sorting Algorithm

Every time the board loads (`GET /`), active tasks are ranked dynamically by an urgency score (`sort_score`) computed in IST (`UTC + 5:30`):

```text
Priority Order (Lowest score floats to top):
  [1]        Overdue tasks (due_date < today)        -> Highlighted overdue card + warning badge
  [2]        Due today or tomorrow (delta in [0, 1]) -> Immediate focus band
  [3 + d]    Upcoming dated tasks (d = days left)    -> Nearest deadline first
  [500-700]  Undated active tasks                    -> High (500) > Medium (600) > Low (700)
  [9999]     Completed tasks (status == 'Done')      -> Archived cleanly at the bottom
```

---

## System Architecture

```mermaid
flowchart TB
    subgraph Client["Client Layer (Browser)"]
        UI["Jinja2 + Vanilla JS + CSS Themes<br/>SortableJS • Chart.js • FullCalendar"]
        WSClient["Socket.IO Client<br/>Scoped Room Listener"]
    end

    subgraph App["Flask Application Server (Eventlet WSGI)"]
        Proxy["ProxyFix Middleware<br/>HTTPS Scheme & Host Resolution"]
        Sec["Flask-WTF CSRF + Security Headers"]
        Auth["Flask-Login + Authlib<br/>Google OAuth 2.0"]
        API["REST Endpoints & Board Engine"]
        RT["Flask-SocketIO<br/>Private Room Router: user_&lt;id&gt;"]
        Job["APScheduler Cron<br/>08:00 Daily Briefing"]
    end

    subgraph Data["Persistence & External Services"]
        DB[("SQLAlchemy ORM<br/>SQLite (Dev) / PostgreSQL (Prod)")]
        FS[("Static Uploads<br/>5 MB Cap + Allowlist")]
        SMTP["Gmail SMTP (TLS 587)<br/>Share Alerts & Morning Agenda"]
    end

    UI -- "HTTPS + X-CSRFToken" --> Proxy --> Sec --> API
    UI -- "OAuth 2.0 / Session" --> Auth --> DB
    WSClient <-- "WebSocket Events" --> RT
    API --> DB
    API --> FS
    API --> RT
    API -. "Background Task" .-> SMTP
    Job --> DB
    Job -. "08:00 Daily" .-> SMTP
```

### Real-Time Event Flow (Zero-Reload Sync & Scoped Rooms)

```mermaid
sequenceDiagram
    autonumber
    actor Owner as User A (Owner)
    participant Flask as Flask + SocketIO
    participant DB as SQLAlchemy DB
    actor Collab as User B (Collaborator)

    Owner->>Flask: WS connect (authenticated)
    Flask-->>Owner: join_room("user_A")
    Collab->>Flask: WS connect (authenticated)
    Flask-->>Collab: join_room("user_B")

    Owner->>Flask: POST /update_status {task_id, new_status: "Done"} + X-CSRFToken
    Flask->>DB: Update task.status, Award +10 XP, Insert ActivityLog
    DB-->>Flask: Commit OK + Fresh Board Stats
    Flask-->>Owner: 200 JSON {success, progress, counts, xp, badge}
    Note over Owner: DOM updates instantly (No page reload + Confetti)
    Flask-->>Collab: emit("board_changed", room="user_B")
    Note over Collab: Toast notification displayed; unrelated users receive nothing
```

---

## Database Schema

<details>
<summary><strong>View Entity-Relationship Diagram (7 SQLAlchemy Models / Tables)</strong></summary>
<br />

```mermaid
erDiagram
    USER ||--o{ TASK : owns
    USER ||--o{ ACTIVITY_LOG : generates
    USER ||--o{ COMMENT : writes
    USER }o--o{ TASK : "collaborates via task_collaborators"
    TASK ||--o{ SUB_TASK : contains
    TASK ||--o{ COMMENT : has
    TASK ||--o{ ATTACHMENT : stores

    USER {
        int id PK
        string username UK
        string display_name
        string profile_pic
        string password
        int xp
        boolean leaderboard_opted_in
    }

    TASK {
        int id PK
        string name
        string category
        string priority
        string due_date
        string status
        text description
        int user_id FK
        datetime date_created
    }

    SUB_TASK {
        int id PK
        string title
        boolean is_completed
        int task_id FK
    }

    COMMENT {
        int id PK
        string text
        datetime timestamp
        int task_id FK
        int user_id FK
    }

    ATTACHMENT {
        int id PK
        string file_path
        int task_id FK
    }

    ACTIVITY_LOG {
        int id PK
        string description
        datetime timestamp
        int user_id FK
    }
```

> [!NOTE]
> On startup, `app.py` executes `db.create_all()` alongside a safe idempotent `ALTER TABLE` check for `leaderboard_opted_in`, enabling upgrades on existing SQLite and PostgreSQL databases without manual migrations.

</details>

---

## Security & Threat Model

| Security Vector | Implemented Defense | Enforcement Point |
| :--- | :--- | :--- |
| **Cross-Site Request Forgery (CSRF)** | Global `Flask-WTF` `CSRFProtect` validating `csrf_token` on all HTML forms and `X-CSRFToken` header on all JSON `fetch()` mutations | `app.py`, all `POST` forms & JS `postJSON()` |
| **Cross-Site Scripting (XSS)** | Strict client-side DOM escaping (`escapeHTML()`) before rendering comments, sub-tasks, collaborator chips, and leaderboard names | `index.html`, `chat.html` |
| **Cross-User Data Leakage** | Private Socket.IO rooms (`user_<id>`) + server-side participant verification (`owner` or `collaborator`) on every read/write route | `emit_to_users()`, route guards |
| **Destructive Action Abuse** | Task deletion strictly restricted to `POST /delete/<tid>` (owner-only) with client confirmation prompt | `delete_task()`, `index.html` |
| **Credential Exposure** | Passwords hashed with `pbkdf2:sha256` (Google OAuth accounts receive `secrets.token_urlsafe(20)` random hashes) | `register()`, `google_authorize()`, `change_password()` |
| **Session & Header Hardening** | `HttpOnly`, `SameSite=Lax`, production `Secure` cookies; `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy` | `app.config`, `@app.after_request` |
| **Malicious File Uploads** | `5 MB` cap (`MAX_CONTENT_LENGTH`), strict extension allowlist (`png, jpg, jpeg, gif, webp, pdf, txt, docx`), `secure_filename()` + random hex prefix | `upload_attachment()`, `update_profile()` |
| **DB Connection Drops (Cloud)** | SQLAlchemy engine configured with `pool_pre_ping=True`, `pool_recycle=270`, `pool_timeout=20`, and auto `postgres://` URI normalization | `SQLALCHEMY_ENGINE_OPTIONS` |

---

## Tech Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,flask,html,css,js,sqlite,postgres,git,github,vscode" alt="Tech Stack Icons" />

</div>

| Domain | Tools & Libraries |
| :--- | :--- |
| **Core Backend** | `Python 3.10+`, `Flask`, `Flask-SQLAlchemy`, `Flask-Login`, `Eventlet`, `Gunicorn` |
| **Real-Time & Jobs** | `Flask-SocketIO`, `APScheduler` |
| **Security & Auth** | `Flask-WTF`, `Werkzeug Security`, `Authlib` (Google OAuth 2.0), `ProxyFix` |
| **Frontend & UI** | `Jinja2`, `Vanilla ES6+`, `CSS Variables` (Light/Dark sync), `SortableJS`, `Chart.js`, `FullCalendar v6`, `Canvas Confetti` |
| **Exports & Mail** | `FPDF`, `csv`, `smtplib` (Gmail TLS) |

---

## API Contract

<details>
<summary><strong>Explore REST Endpoints & JSON Payloads</strong></summary>
<br />

> [!TIP]
> All `POST` JSON requests require an active session cookie and the `X-CSRFToken` header sourced from `<meta name="csrf-token">`.

### Key Endpoints

| Method | Endpoint | Auth / Role | Purpose |
| :--- | :--- | :--- | :--- |
| `POST` | `/add` | Authenticated | Create new task in `Backlog` |
| `POST` | `/update_status` | Owner / Collab | Move card across columns & return live board stats |
| `POST` | `/delete/<tid>` | Owner Only | Permanently delete task & cascade children |
| `POST` | `/share_task` | Owner Only | Add collaborator, emit WebSocket toast & send email |
| `GET` | `/get_collaborators/<tid>` | Owner / Collab | List collaborators on a task |
| `POST` | `/remove_collaborator/<tid>/<uid>` | Owner Only | Revoke collaborator access |
| `GET` / `POST` | `/get_comments/<tid>` & `/add_comment/<tid>` | Owner / Collab | Fetch or broadcast live task chat messages |
| `GET` / `POST` | `/api/leaderboard` & `/api/leaderboard/toggle` | Authenticated | Fetch Top 10 XP board or toggle opt-in consent |
| `GET` | `/api/heatmap_data` | Authenticated | 120-day completion matrix + streak counters |
| `GET` | `/api/calendar_events` | Authenticated | FullCalendar JSON feed |
| `GET` | `/export` & `/export/pdf` | Authenticated | Download CSV backup or PDF summary report |

### Sample Payloads

**`POST /update_status` — Zero-Reload Board Response**
```json
// Request
{
  "task_id": 14,
  "new_status": "Done"
}

// Response (200 OK)
{
  "success": true,
  "progress": 75,
  "counts": {
    "Backlog": 1,
    "To Do": 0,
    "In Progress": 0,
    "Done": 3
  },
  "xp": 50,
  "badge": "Apprentice 🎖️"
}
```

**`GET /api/leaderboard` — Opt-In Top 10 Ranking**
```json
{
  "opted_in": true,
  "leaderboard": [
    {
      "rank": 1,
      "name": "Bhishmak",
      "xp": 320,
      "badge": "Elite 🥇",
      "is_me": true
    }
  ]
}
```

**`GET /api/heatmap_data` — 120-Day Streak Telemetry**
```json
{
  "activities": {
    "2026-12-19": 2,
    "2026-12-20": 4
  },
  "current_streak": 6,
  "longest_streak": 14,
  "total_active_days": 38
}
```

</details>

---

## Project Structure

<details>
<summary><strong>Inspect Repository Directory Tree</strong></summary>

```text
my-task-app/
├── app.py                        # Flask app, ORM models, Socket.IO rooms, CSRF & APScheduler
├── Procfile                      # Render/Gunicorn Eventlet process configuration
├── requirements.txt              # Pinned Python dependencies
├── make_previews.py              # Optional script to generate SVG UI previews
├── README.md                     # Project documentation
├── screenshot/
│   ├── board-preview.png         # Main Kanban board hero preview
│   ├── dashboard-preview.png     # Heatmap & Chart.js dashboard preview
│   ├── calendar-preview.png      # FullCalendar schedule preview
│   └── chat-preview.png          # Real-time task chat preview
├── static/
│   ├── style.css                 # Base utility styles
│   └── uploads/                  # Runtime directory for user avatars & task attachments
└── templates/
    ├── index.html                # Main Kanban board, modals, Share UI & Top 10 Leaderboard
    ├── dashboard.html            # 120-day heatmap & 3 interactive Chart.js visualizations
    ├── calendar.html             # FullCalendar Month / Week / List view
    ├── chat.html                 # Dedicated full-screen WebSocket chat room
    ├── edit.html                 # Full task editor & attachment manager
    ├── about.html                # Interactive SaaS user guide with search & scrollspy
    ├── login.html                # Split-screen login + Google OAuth 2.0
    ├── register.html             # Matching dark-gold account registration
    ├── security.html             # Theme-synced password management page
    ├── analytics.html            # Supplemental analytics view
    └── base.html                 # Shared alert template
```

</details>

---

## Quick Start

### 1. Clone & Set Up Environment

```bash
git clone [https://github.com/bhishmak529-sys/my-task-app.git](https://github.com/bhishmak529-sys/my-task-app.git)
cd my-task-app
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

| Variable | Required | Default | Description |
| :--- | :---: | :--- | :--- |
| `FLASK_SECRET_KEY` | **Yes (Prod)** | Dev fallback | Cryptographic key for sessions & CSRF tokens |
| `DATABASE_URL` | Optional | `sqlite:///taskpro_live_production.db` | PostgreSQL URI in production (`postgres://` auto-normalized) |
| `GOOGLE_ID` | Optional | `None` | Google Cloud OAuth 2.0 Client ID |
| `GOOGLE_SECRET` | Optional | `None` | Google Cloud OAuth 2.0 Client Secret |
| `SYSTEM_EMAIL` | Optional | `None` | Gmail address for share alerts & 8:00 AM daily agenda |
| `SYSTEM_APP_PASSWORD` | Optional | `None` | 16-character Gmail App Password |
| `PORT` | Optional | `5000` | Server port (auto-falls back to `PORT + 1` if busy locally) |

### 3. Launch Locally

```bash
python app.py
```

Open **`http://127.0.0.1:5000`** in your browser.

---

## Deployment on Render

1. Connect your GitHub repository to a new **Render Web Service**.
2. Set the build and production start commands (Eventlet worker is required for Flask-SocketIO):
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --worker-class eventlet -w 1 app:app`
3. Add all production keys (`FLASK_SECRET_KEY`, `DATABASE_URL`, `GOOGLE_ID`, `GOOGLE_SECRET`, `SYSTEM_EMAIL`, `SYSTEM_APP_PASSWORD`) under **Environment**.
4. Whitelist your production callback URL in **Google Cloud Console**:
   ```text
   [https://my-task-app-hens.onrender.com/login/google/authorize](https://my-task-app-hens.onrender.com/login/google/authorize)
   ```

> [!CAUTION]
> Render's free-tier filesystem is ephemeral. Local files saved inside `static/uploads/` reset on redeploy—for permanent media storage in production, connect an object store such as Cloudinary or AWS S3.

---

## Roadmap

- [x] Zero-reload Kanban board with SortableJS & optimistic UI sync
- [x] Global CSRF protection (`Flask-WTF`), XSS escaping & private Socket.IO rooms
- [x] Task sharing with role-based permissions & real-time task chat rooms
- [x] Opt-in Top 10 XP Leaderboard & 120-day consistency heatmap
- [ ] Cloudinary / S3 integration for persistent cloud file attachments
- [ ] Built-in Pomodoro focus timer linked to active tasks
- [ ] Unicode / Emoji-safe PDF export engine
- [ ] Recurring daily & weekly task templates

---

## License

<div align="center">

If you find **TaskPro Elite** useful, consider giving the repository a **Star**!

[![Open Live App](https://img.shields.io/badge/Try%20TaskPro%20Elite%20Now-5E716A?style=for-the-badge&logo=rocket&logoColor=white)](https://my-task-app-hens.onrender.com)

<sub>Released under the **MIT License**.</sub>

</div>
