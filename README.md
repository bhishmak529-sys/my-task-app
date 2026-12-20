<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:5E716A,55:7A857C,100:A0785D&height=210&section=header&text=TaskPro%20Elite&fontSize=54&fontColor=FFFFFF&fontAlignY=38&desc=Real-Time%20Kanban%20Workspace%20%E2%80%A2%20Team%20Collaboration%20%E2%80%A2%20XP%20Leaderboard&descAlignY=60&descSize=16&animation=fadeIn" alt="TaskPro Elite Banner" />

<p><strong>Zero-Reload Kanban Board &bull; Private WebSocket Rooms &bull; 120-Day Streak Heatmap &bull; Opt-In Top 10 XP Leaderboard</strong></p>

<p>
  <a href="https://my-task-app-hens.onrender.com"><strong>Live Demo</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#workspace-blueprint">Workspace Layout</a>
  &nbsp;&middot;&nbsp;
  <a href="#feature-highlights">Features</a>
  &nbsp;&middot;&nbsp;
  <a href="#gamification--urgency-engine">XP Engine</a>
  &nbsp;&middot;&nbsp;
  <a href="#system-architecture">Architecture</a>
  &nbsp;&middot;&nbsp;
  <a href="#database-schema">Database ERD</a>
  &nbsp;&middot;&nbsp;
  <a href="#api-contract">API Docs</a>
  &nbsp;&middot;&nbsp;
  <a href="#quick-start">Quick Start</a>
</p>

<p>
  <code>Python 3</code> &nbsp;
  <code>Flask + SocketIO</code> &nbsp;
  <code>SQLAlchemy</code> &nbsp;
  <code>CSRF + Google OAuth 2.0</code> &nbsp;
  <code>Eventlet</code> &nbsp;
  <code>Render</code>
</p>

</div>

---

> [!IMPORTANT]
> **Live Production App:** **[https://my-task-app-hens.onrender.com](https://my-task-app-hens.onrender.com)** — Sign in with Email/Password or one-click **Google OAuth 2.0**.
> *(Hosted on Render's free tier; after inactivity, the first load typically takes around 30–50 seconds to wake up.)*

---

## Why TaskPro Elite?

Most task trackers are either overly heavy enterprise suites or simple CRUD lists that reload the entire page on every click. **TaskPro Elite** focuses on speed, clean privacy defaults, and built-in momentum:

| Traditional Task Trackers | TaskPro Elite |
| :--- | :--- |
| Full-page reloads after moving or updating a task | **Zero-reload optimistic DOM sync** updates completion %, column counts, XP, and rank badge live |
| Broadcasts Socket.IO events to every connected user | **Private per-user rooms** (`user_<id>`) deliver live updates strictly to task participants |
| Static chronological task order | **Urgency scoring engine** automatically pushes overdue and due-soon tasks to the top |
| Public user rankings without consent | **Opt-in Top 10 Leaderboard** — join or leave anytime with one click |
| Plain cards without context | **Task-scoped notes, checklists, 5 MB file attachments, live chat rooms, CSV/PDF exports & morning email agenda** |

---

## Workspace Blueprint

```text
+---------------------------------------------------------------------------------------------------+
|  [DP]  TaskPro Elite  [Settings]              [Calendar] [Activity] [CSV] [PDF] [Dashboard]       |
|        Welcome back, User! [Novice (40 XP)]   [Dark] [Leaderboard]                                |
+---------------------------------------------------------------------------------------------------+
|  Overall Board Progress                                                            75% Completed  |
|  [=========================================================================.....................] |
+---------------------------------------------------------------------------------------------------+
|  [ What needs to be done? ]   [ Due Date ]   [ Category v ]   [ Priority v ]   [ + Add to Backlog]|
+---------------------------------------------------------------------------------------------------+
|  [ Quick search tasks by name... ]    [ All Categories v ]  [ All Priorities v ]  [ Filter ] [X]  |
+---------------------------------------------------------------------------------------------------+
|  BACKLOG (1)          |  TO DO (1)            |  IN PROGRESS (1)      |  DONE (3)        [Clear]  |
|  +-----------------+  |  +-----------------+  |  +-----------------+  |  +---------------------+  |
|  | WORK  | MEDIUM  |  |  | HIGH  | OVERDUE |  |  | WORK  | SHARED  |  |  | SECURITY            |  |
|  | API Docs        |  |  | Render Deploy   |  |  | Live Chat UI    |  |  | ~~CSRF Hardening~~  |  |
|  | Due: 26 Dec     |  |  | Due: 18 Dec     |  |  | 3 Chat | 2 File |  |  | +10 XP Earned       |  |
|  | [Edit] [Move >] |  |  | [Edit] [Move >] |  |  | [Edit] [Finish] |  |  +---------------------+  |
|  +-----------------+  |  +-----------------+  |  +-----------------+  |  +---------------------+  |
+---------------------------------------------------------------------------------------------------+
```

> [!NOTE]
> Clicking any task card opens its full modal workspace: **Description**, **Share & Collaborators**, **Team Discussion (+ Open Full Chat)**, **Sub-Task Checklist**, and **Horizontal Attachment Gallery with Lightbox**.

---

## Feature Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Zero-Reload Kanban Engine</h3>
      <ul>
        <li>4-stage workflow: <code>Backlog</code> &rarr; <code>To Do</code> &rarr; <code>In Progress</code> &rarr; <code>Done</code>.</li>
        <li>Desktop drag-and-drop powered by <strong>SortableJS</strong> plus quick-move buttons for mobile.</li>
        <li>Live DOM updates for board completion %, column counters, XP, and rank without refreshing.</li>
        <li>Instant client-side keyword search plus server-side Category and Priority filtering.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Real-Time Collaboration &amp; Chat</h3>
      <ul>
        <li>Share individual tasks by username or email with an in-app WebSocket toast and Gmail SMTP alert.</li>
        <li>Role-based permissions: collaborators can edit, move, comment, and upload; only owners can delete tasks or revoke access.</li>
        <li>Inline modal discussion feed plus dedicated full-screen WebSocket chat room (<code>/chat/&lt;id&gt;</code>).</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Gamification &amp; Top 10 Leaderboard</h3>
      <ul>
        <li>Moving a task to <code>Done</code> awards <strong>+10 XP</strong>; moving it back automatically reverses <strong>-10 XP</strong>.</li>
        <li>5 rank tiers: <code>Novice</code> &rarr; <code>Apprentice</code> &rarr; <code>Pro</code> &rarr; <code>Elite</code> &rarr; <code>Legend</code>.</li>
        <li>Opt-in global <strong>Top 10 Leaderboard</strong> with instant Join/Leave privacy controls and confetti celebrations.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Analytics, Exports &amp; Automation</h3>
      <ul>
        <li><strong>120-day activity heatmap</strong> tracking Current Streak, Longest Streak, and Active Days.</li>
        <li>3 interactive <strong>Chart.js</strong> graphs (Status Donut, Priority Bar, Category Pie) + <strong>FullCalendar v6.1.8</strong> schedule view.</li>
        <li>One-click <strong>CSV backup</strong> (<code>TaskPro_Elite_Backup.csv</code>) and <strong>PDF report</strong> (<code>TaskPro_Report.pdf</code>).</li>
        <li>Automated daily email agenda job via <code>APScheduler</code> (scheduled at <code>08:00</code> server time, checking IST due dates).</li>
      </ul>
    </td>
  </tr>
</table>

---

## Gamification & Urgency Engine

### 1. XP Progression & Rank Tiers

| Rank Badge | XP Range | Completed Tasks | Notes |
| :--- | :---: | :---: | :--- |
| **Novice** | `0 – 49 XP` | `0 – 4` | Starting tier for every new account |
| **Apprentice** | `50 – 149 XP` | `5 – 14` | Computed dynamically via `@property` on `User` |
| **Pro** | `150 – 299 XP` | `15 – 29` | Updates live in header & Settings progress bar |
| **Elite** | `300 – 499 XP` | `30 – 49` | Displayed alongside score in Top 10 Leaderboard |
| **Legend** | `500+ XP` | `50+` | Progress bar cap (`500 / 500 XP`) |

### 2. Smart Urgency Sorting Algorithm

On every `GET /` load, tasks are ordered by an integer `sort_score` computed against the current IST date (`UTC + 5:30`):

```text
Lowest sort_score floats to the top of each column:
  [1]        Overdue tasks (due_date < today)         -> Highlighted overdue card + warning badge
  [2]        Due today or tomorrow (delta in [0, 1])  -> Immediate focus band
  [3 + d]    Upcoming dated tasks (d = days left)     -> Nearest deadline first
  [500-700]  Undated active tasks                     -> High (500) > Medium (600) > Low (700)
  [9999]     Completed tasks (status == 'Done')       -> Settled cleanly at the bottom
```

---

## System Architecture

```mermaid
flowchart TB
    subgraph Client["Client Layer (Browser)"]
        UI["Jinja2 + Vanilla JS + CSS Themes<br/>SortableJS &bull; Chart.js &bull; FullCalendar"]
        WSClient["Socket.IO Client (4.0.1)<br/>Private Room Listener"]
    end

    subgraph App["Flask Application Server (Eventlet WSGI)"]
        Proxy["ProxyFix Middleware<br/>HTTPS Scheme &amp; Host Headers"]
        Sec["Flask-WTF CSRF + Security Headers"]
        Auth["Flask-Login + Authlib<br/>Google OAuth 2.0"]
        API["REST Routes &amp; Board Engine"]
        RT["Flask-SocketIO<br/>Private Room Router: user_&lt;id&gt;"]
        Job["APScheduler Cron (08:00)<br/>Daily Agenda Job"]
    end

    subgraph Data["Persistence &amp; External Services"]
        DB[("SQLAlchemy ORM<br/>SQLite (Dev) / PostgreSQL (Prod)")]
        FS[("static/uploads/<br/>5 MB Cap + Allowlist")]
        SMTP["Gmail SMTP (TLS 587)<br/>Share Alerts &amp; Morning Agenda"]
    end

    UI -- "HTTPS + X-CSRFToken" --> Proxy --> Sec --> API
    UI -- "OAuth 2.0 / Session" --> Auth --> DB
    WSClient <-- "Scoped WebSocket Events" --> RT
    API --> DB
    API --> FS
    API --> RT
    API -. "Background Task" .-> SMTP
    Job --> DB
    Job -. "Scheduled Run" .-> SMTP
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
    Note over Owner: DOM updates immediately (No reload + Confetti)
    Flask-->>Collab: emit("board_changed", room="user_B")
    Note over Collab: Toast notification displayed; unrelated users receive nothing
```

---

## Database Schema

<details>
<summary><strong>Expand Entity-Relationship Diagram (7 SQLAlchemy Models / Tables)</strong></summary>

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
> On startup, `app.py` runs `db.create_all()` along with a safe `ALTER TABLE "user" ADD COLUMN leaderboard_opted_in BOOLEAN DEFAULT FALSE` check wrapped in rollback handling, so existing databases upgrade smoothly.

</details>

---

## Security & Threat Model

| Security Vector | Implemented Defense | Enforcement Point |
| :--- | :--- | :--- |
| **CSRF Attacks** | Global `Flask-WTF` `CSRFProtect` enforcing `csrf_token` on HTML forms and `X-CSRFToken` on JSON `fetch()` calls | `app.py`, forms & `postJSON()` |
| **XSS Injection** | Client-side DOM escaping (`escapeHTML()`) before injecting comments, sub-tasks, collaborator chips, and leaderboard names | `index.html`, `chat.html` |
| **Cross-User Leakage** | Private Socket.IO rooms (`user_<id>`) + owner/collaborator authorization checks on every task route | `emit_to_users()`, route guards |
| **Unauthorized Deletion** | Permanent delete restricted strictly to `POST /delete/<tid>` (owner-only) with user confirmation dialog | `delete_task()`, `index.html` |
| **Credential Storage** | Password hashing via `pbkdf2:sha256`; OAuth-created accounts get random `secrets.token_urlsafe(20)` hashes | `register()`, `google_authorize()`, `change_password()` |
| **Cookies & Headers** | `HttpOnly`, `SameSite=Lax`, `Secure` (when `RENDER` env var is set); `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy` | `app.config`, `@app.after_request` |
| **File Upload Abuse** | `5 MB` cap (`MAX_CONTENT_LENGTH`), extension allowlist (`png, jpg, jpeg, gif, webp, pdf, txt, docx`), `secure_filename()` + random hex prefix | `upload_attachment()`, `update_profile()` |
| **Cloud DB Drops** | `pool_pre_ping=True`, `pool_recycle=270`, `pool_timeout=20`, and automatic `postgres://` URI normalization | `SQLALCHEMY_ENGINE_OPTIONS` |

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & WSGI** | `Python 3`, `Flask`, `Flask-SQLAlchemy`, `Flask-Login`, `Eventlet`, `Gunicorn` |
| **Real-Time & Scheduler** | `Flask-SocketIO`, `Socket.IO 4.0.1` (client), `APScheduler` |
| **Security & Auth** | `Flask-WTF` (CSRF), `Werkzeug Security` (`pbkdf2:sha256`), `Authlib` (Google OAuth 2.0), `ProxyFix` |
| **Frontend & Libraries** | `Jinja2`, `Vanilla JavaScript`, `CSS Custom Properties`, `SortableJS`, `Chart.js`, `FullCalendar 6.1.8`, `Canvas Confetti 1.6.0` |
| **Exports & Notifications** | `FPDF`, Python `csv`, `smtplib` (Gmail TLS port `587`) |
| **Database & Hosting** | `SQLite` (local development), `PostgreSQL` (production), `Render` |

---

## API Contract

<details>
<summary><strong>Expand REST Endpoints &amp; Sample JSON Payloads</strong></summary>

<br />

> [!TIP]
> Every JSON `POST` request requires an active session cookie plus the `X-CSRFToken` header sourced from `<meta name="csrf-token">`.

### Core Endpoints

| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/add` | Authenticated | Create a new task in `Backlog` |
| `POST` | `/update_status` | Owner / Collab | Move task across columns & return live board stats |
| `POST` | `/delete/<tid>` | Owner Only | Permanently delete task & cascade child records |
| `POST` | `/share_task` | Owner Only | Add collaborator, emit WebSocket toast & trigger email alert |
| `GET` | `/get_collaborators/<tid>` | Owner / Collab | List current collaborators on a task |
| `POST` | `/remove_collaborator/<tid>/<uid>` | Owner Only | Remove collaborator from a task |
| `GET` / `POST` | `/get_subtasks/<tid>` & `/add_subtask/<tid>` | Owner / Collab | Read or add checklist sub-tasks |
| `POST` | `/toggle_subtask/<sid>` & `/delete_subtask/<sid>` | Owner / Collab | Toggle completion or remove a sub-task |
| `GET` / `POST` | `/get_comments/<tid>` & `/add_comment/<tid>` | Owner / Collab | Fetch or broadcast live chat messages |
| `GET` / `POST` | `/api/leaderboard` & `/api/leaderboard/toggle` | Authenticated | Fetch Top 10 XP rankings or toggle opt-in consent |
| `GET` | `/api/heatmap_data` | Authenticated | Fetch 120-day completion map & streak counters |
| `GET` | `/api/calendar_events` | Authenticated | Fetch FullCalendar JSON events |
| `GET` | `/export` & `/export/pdf` | Authenticated | Download CSV backup or PDF board report |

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

**`GET /api/leaderboard` — Opt-In Top 10 Rankings**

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

**`POST /api/leaderboard/toggle` — Join / Leave**

```json
{
  "join": true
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
<summary><strong>Expand Repository Directory Tree</strong></summary>

```text
my-task-app/
├── app.py                   # Flask app, ORM models, Socket.IO rooms, CSRF & APScheduler
├── Procfile                 # Production Gunicorn + Eventlet launch configuration
├── requirements.txt         # Pinned Python dependencies
├── README.md                # Project documentation
├── static/
│   └── uploads/             # Runtime folder for profile pictures & task attachments
└── templates/
    ├── index.html           # Main Kanban board, modals, Share UI & Top 10 Leaderboard
    ├── dashboard.html       # 120-day heatmap & 3 Chart.js visualizations
    ├── calendar.html        # FullCalendar Month / Week / List view
    ├── chat.html            # Dedicated full-screen WebSocket chat room
    ├── edit.html            # Full task editor & attachment manager
    ├── about.html           # Interactive documentation page with search & scrollspy
    ├── login.html           # Split-screen login + Google OAuth 2.0
    ├── register.html        # Matching dark-gold account registration
    ├── security.html        # Theme-synced password change page
    └── base.html            # Shared alert layout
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

Create a `.env` file in the project root (keep it excluded from Git):

| Variable | Required | Default | Description |
| :--- | :---: | :--- | :--- |
| `FLASK_SECRET_KEY` | **Yes (Prod)** | Dev fallback | Secret key for sessions & CSRF tokens |
| `DATABASE_URL` | Optional | `sqlite:///taskpro_live_production.db` | PostgreSQL URI in production (`postgres://` auto-normalized) |
| `GOOGLE_ID` | Optional | `None` | Google Cloud OAuth 2.0 Client ID |
| `GOOGLE_SECRET` | Optional | `None` | Google Cloud OAuth 2.0 Client Secret |
| `SYSTEM_EMAIL` | Optional | `None` | Gmail address for share alerts & daily agenda |
| `SYSTEM_APP_PASSWORD` | Optional | `None` | 16-character Gmail App Password |
| `PORT` | Optional | `5000` | Server port (auto-falls back to `PORT + 1` locally if busy) |

### 3. Run Locally

```bash
python app.py
```

Open **`http://127.0.0.1:5000`** in your browser.

---

## Deployment on Render

1. Connect your GitHub repository to a **Render Web Service**.
2. Set the build and start commands (Eventlet worker is required for Flask-SocketIO):
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --worker-class eventlet -w 1 app:app`
3. Add your production environment variables (`FLASK_SECRET_KEY`, `DATABASE_URL`, `GOOGLE_ID`, `GOOGLE_SECRET`, `SYSTEM_EMAIL`, `SYSTEM_APP_PASSWORD`) in the Render dashboard.
4. Add your production callback URI inside **Google Cloud Console**:

```text
[https://my-task-app-hens.onrender.com/login/google/authorize](https://my-task-app-hens.onrender.com/login/google/authorize)
```

> [!CAUTION]
> Render's free-tier filesystem is ephemeral. Files uploaded to `static/uploads/` typically reset on redeploy — use object storage (such as Cloudinary or AWS S3) if you need permanent file persistence in production.

---

## Roadmap

- [x] Zero-reload Kanban board with SortableJS & live DOM updates
- [x] CSRF protection (`Flask-WTF`), XSS escaping & private Socket.IO rooms
- [x] Task sharing with owner/collaborator permissions & real-time chat rooms
- [x] Opt-in Top 10 XP Leaderboard & 120-day streak heatmap
- [ ] Persistent cloud media storage (Cloudinary / S3) for attachments & avatars
- [ ] Built-in Pomodoro focus timer linked to active tasks
- [ ] Unicode / Emoji-safe PDF export font support
- [ ] Recurring daily & weekly task templates

---

<div align="center">

**Try the live workspace:** [https://my-task-app-hens.onrender.com](https://my-task-app-hens.onrender.com)

<sub>If TaskPro Elite helped you, consider starring the repository.</sub>

</div>
