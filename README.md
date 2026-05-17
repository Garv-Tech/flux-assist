<!---------------------------------------------------------------------------->
<!--                        FLUX ASSIST — README.md                         -->
<!--               Replace all placeholder images before publishing.        -->
<!--               Search for YOUR_USERNAME and replace throughout.         -->
<!---------------------------------------------------------------------------->

<div align="center">

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!--  BANNER — Replace with your actual banner image                        -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- <img src="assets/branding/banner.png" alt="Flux Assist" width="100%"> -->

<img
  src="https://via.placeholder.com/1200x300/0d1117/4f9cf9?text=+[+BANNER+HERE+]+"
  alt="Flux Assist — Banner"
  width="100%"
  style="border-radius: 8px;"
/>

<br/>
<br/>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!--  LOGO — Replace with your actual logo                                  -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- <img src="assets/branding/flux_assist_logo.png" width="100" alt="Flux Assist"> -->

<img
  src="https://via.placeholder.com/100x100/0d1117/4f9cf9?text=FA"
  alt="Flux Assist Logo"
  width="100"
/>

<br/>
<br/>

<h1>Flux&nbsp;Assist</h1>

<p><em>A calm, capable desktop companion — built for focus, built to last.</em></p>

<br/>

<!-- Primary Badges -->
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)&nbsp;
[![Windows](https://img.shields.io/badge/Windows-10%20%2F%2011-0078D4?style=flat-square&logo=windows&logoColor=white)](https://www.microsoft.com/windows)&nbsp;
[![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-6D28D9?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)&nbsp;
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)&nbsp;
[![Status](https://img.shields.io/badge/Status-Active%20Development-f59e0b?style=flat-square)](#-development-status)&nbsp;
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-4f9cf9?style=flat-square&logo=github)](CONTRIBUTING.md)

<br/>

<!-- Social Badges -->
[![GitHub Stars](https://img.shields.io/github/stars/YOUR_USERNAME/flux-assist?style=flat-square&color=facc15&label=%E2%AD%90%20Stars)](https://github.com/YOUR_USERNAME/flux-assist/stargazers)&nbsp;
[![GitHub Forks](https://img.shields.io/github/forks/YOUR_USERNAME/flux-assist?style=flat-square&color=8b5cf6&label=Forks)](https://github.com/YOUR_USERNAME/flux-assist/network/members)&nbsp;
[![Open Issues](https://img.shields.io/github/issues/YOUR_USERNAME/flux-assist?style=flat-square&color=ef4444&label=Open%20Issues)](https://github.com/YOUR_USERNAME/flux-assist/issues)&nbsp;
[![Last Commit](https://img.shields.io/github/last-commit/YOUR_USERNAME/flux-assist?style=flat-square&color=22c55e&label=Last%20Commit)](https://github.com/YOUR_USERNAME/flux-assist/commits/main)&nbsp;
[![Repo Size](https://img.shields.io/github/repo-size/YOUR_USERNAME/flux-assist?style=flat-square&label=Size)](https://github.com/YOUR_USERNAME/flux-assist)

<br/>
<br/>

**[Overview](#-overview)** &nbsp;·&nbsp;
**[Why Flux Assist?](#-why-flux-assist)** &nbsp;·&nbsp;
**[Features](#-features)** &nbsp;·&nbsp;
**[Screenshots](#-screenshots)** &nbsp;·&nbsp;
**[Architecture](#-architecture)** &nbsp;·&nbsp;
**[Getting Started](#-getting-started)** &nbsp;·&nbsp;
**[Contributing](#-contributing)** &nbsp;·&nbsp;
**[Roadmap](#-roadmap)** &nbsp;·&nbsp;
**[FAQ](#-faq)**

<br/>

</div>

---

<br/>

## Overview

Most utility software fails in one of two directions. It either does too little — a single widget that barely justifies a shortcut — or far too much, demanding accounts, subscriptions, and system resources just to remind you of a meeting.

**Flux Assist** lives in the space between. It is a modular Windows desktop application that quietly handles the practical side of a productive workday: reminders that actually fire, a performance monitor that doesn't consume the resources it's watching, screen time data that belongs entirely to you, and focus tools that don't gamify your concentration.

It runs in the background. It surfaces the right information when you need it. And it stays invisible when you don't.

> *The best utility software is the kind you forget is running — until the moment you need it.*

No cloud dependency. No telemetry. No account required. Just a well-built tool that does what it says, on your machine, under your control.

<br/>

---

<br/>

## Why Flux Assist?

There is no shortage of productivity software. There is, however, a real shortage of tools that respect your machine, your data, and your attention — all at the same time.

**The problems Flux Assist is built to solve:**

- Most desktop utilities require accounts or cloud sync to unlock basic functionality
- Electron-based apps consume hundreds of megabytes to render what are essentially web pages
- Lightweight tools often sacrifice usability to stay small, forcing workarounds
- Almost none are architected to welcome contributors or evolve gracefully over time

Flux Assist is different in each of these respects. It is local-first by design. Modular by architecture. Open-source in the genuine sense — a codebase you can actually read, understand, and build on without fighting the structure.

Your data lives in plain JSON files on your own drive. The architecture is documented because readable code and clear documentation are both part of the product. And the project is built with long-term growth in mind — not just for the current feature set, but for the contributors and community that will shape its future.

<br/>

---

<br/>

## Philosophy

Three principles govern every decision made in this codebase — from UI interactions to background service design.

<br/>

**Calm over clever.**

Every notification, animation, and alert should earn its place. Flux Assist is not trying to impress you. Visual feedback exists to inform, not to demonstrate capability. If an interaction can be simpler, it will be.

<br/>

**Local first, always.**

No feature in Flux Assist requires an internet connection to operate (diagnostics being the deliberate exception, and even those are user-initiated). Your reminders, usage history, and preferences are JSON files on your own drive. There are no accounts, no cloud sync, and no background data collection. This is not a privacy policy — it is an architectural commitment.

<br/>

**Open means genuinely open.**

The codebase is layered and documented because contributors deserve a codebase they can actually understand. Modules are isolated so that a developer working on the focus timer doesn't need to internalise the NLP engine. The architecture is described because good documentation is part of the product — not an afterthought to be written after the fact.

<br/>

---

<br/>

## Development Status

Flux Assist is in **active development**. The core module framework is stable and usable. Some areas are more polished than others — the table below is an honest picture of where the project stands today.

<br/>

| Module / Feature | Status |
|---|---|
| Home dashboard | ✅&nbsp; Stable |
| Reminder system + background service | ✅&nbsp; Stable |
| Screen time tracking | ✅&nbsp; Stable |
| Performance monitor | ✅&nbsp; Stable |
| Internet diagnostics | ✅&nbsp; Stable |
| Storage analyser | ✅&nbsp; Stable |
| Focus mode | ✅&nbsp; Stable |
| Built-in assistant (NLP) | 🔄&nbsp; In progress |
| Settings panel | 🔄&nbsp; In progress |
| Onboarding flow | 🔄&nbsp; In progress |
| System tray / background mode | 📋&nbsp; Planned |
| Plugin extension API | 📋&nbsp; Planned |
| Auto-update mechanism | 📋&nbsp; Planned |
| Cross-platform support | 🔭&nbsp; Long-term |

<br/>

If you're evaluating the project as a potential contributor, this table tells you where help would be most meaningful right now.

<br/>

---

<br/>

## Features

<details open>
<summary><strong>&nbsp;Home Dashboard</strong></summary>
<br/>

A unified launchpad — not a news feed. The home screen presents a calm overview of active modules and recent system activity. Every section of the application is one click away. The layout is deliberately spare because a dashboard that competes for your attention has already failed at its job.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Reminders</strong></summary>
<br/>

Create, edit, and manage timed reminders through a clean interface. Reminders persist across restarts through local JSON storage and fire as native Windows desktop notifications via `pywin32`. The reminder service runs independently of the UI — closing the main window does not cancel pending reminders. Your schedule keeps running whether the application window is open or not.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Screen Time Tracking</strong></summary>
<br/>

Passive, automatic tracking of application usage across sessions — no manual input, no configuration required. The tracking service operates silently in the background. Daily and historical summaries are available through the Screen Time module whenever you want them. All data is stored in `data/usage.json`: plain, human-readable, and entirely yours.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Performance Monitor</strong></summary>
<br/>

Real-time CPU, RAM, and disk utilisation through `psutil`. The polling interval is lightweight and configurable. The display updates at a sensible cadence — fast enough to be useful, slow enough not to become a distraction. Designed for a quick pulse-check rather than a full system profiler.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Internet Diagnostics</strong></summary>
<br/>

Connectivity testing, latency measurement, and DNS resolution checks — presented in plain language rather than terminal output. Built for the moment when something feels slow and you want to know whether the issue is your machine, your network, or the wider internet, without opening a command prompt.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Storage Analyser</strong></summary>
<br/>

Disk space overview per drive, with clear visual indicators of used versus available space. Surfaces storage pressure at a glance. This is the "quick check before a large install" view — intentionally focused rather than a deep-scan utility.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Focus Mode</strong></summary>
<br/>

A session manager built around configurable work and break intervals. Start a session, receive a measured notification when it's time to pause, and resume when you're ready. The timer runs independently of the application window. No streak-tracking. No productivity scoring. No gamification. Just a clean, reliable tool for structuring your time — one that respects your autonomy rather than trying to manage it.

<br/>
</details>

<details open>
<summary><strong>&nbsp;Built-in Assistant</strong></summary>
<br/>

A conversational assistant powered by a local NLP engine (`zynox_core/nlp.py`), with optional voice input through `SpeechRecognition`. Handles productivity-oriented queries — setting reminders, checking system status, navigating between modules, answering questions about the application itself. Fully local by default. No external API calls. No data leaves the machine.

This module is the most active area of development. Contributions to `zynox_core/nlp.py` and `ui/assistant.py` are particularly welcome.

<br/>
</details>

<br/>

---

<br/>

## Screenshots

> Replace each placeholder below with a real screenshot before publishing. Recommended dimensions: **1280×800** at 1× scaling, exported as PNG.

<br/>

<div align="center">

**Home Dashboard**

<!-- [SCREENSHOT HERE] -->
<img
  src="https://via.placeholder.com/900x560/0d1117/4f9cf9?text=[+SCREENSHOT+%E2%80%94+Home+Dashboard+]"
  alt="Home Dashboard Screenshot"
  width="88%"
/>

<br/><br/>

**Reminders Module**

<!-- [SCREENSHOT HERE] -->
<img
  src="https://via.placeholder.com/900x560/0d1117/22c55e?text=[+SCREENSHOT+%E2%80%94+Reminders+Module+]"
  alt="Reminders Screenshot"
  width="88%"
/>

<br/><br/>

**Performance Monitor**

<!-- [SCREENSHOT HERE] -->
<img
  src="https://via.placeholder.com/900x560/0d1117/f59e0b?text=[+SCREENSHOT+%E2%80%94+Performance+Monitor+]"
  alt="Performance Monitor Screenshot"
  width="88%"
/>

<br/><br/>

**Focus Mode — Session in Progress**

<!-- [GIF DEMO HERE] -->
<img
  src="https://via.placeholder.com/900x560/0d1117/8b5cf6?text=[+GIF+DEMO+%E2%80%94+Focus+Mode+]"
  alt="Focus Mode Demo"
  width="88%"
/>

<br/><br/>

**Built-in Assistant**

<!-- [SCREENSHOT HERE] -->
<img
  src="https://via.placeholder.com/900x560/0d1117/ec4899?text=[+SCREENSHOT+%E2%80%94+Assistant+Module+]"
  alt="Assistant Module Screenshot"
  width="88%"
/>

</div>

<br/>

---

<br/>

## Architecture

Flux Assist is structured as three clearly separated layers. Each layer has a single, well-defined responsibility. The separation is enforced by convention and documented deliberately — it keeps any individual module understandable in isolation and ensures contributors can work in one area without needing to understand the entire system.

<br/>

```
┌─────────────────────────────────────────────────────────────────┐
│                          UI  LAYER                              │
│                                                                 │
│   ui/                                                           │
│   Per-module screens, layouts, components, and widgets.         │
│   Renders state — does not own it.                              │
│                                                                 │
│   home · reminders · focus · performance · screentime           │
│   internet · storage · assistant                                │
└──────────────────────────────┬──────────────────────────────────┘
                               │ calls into
┌──────────────────────────────▼──────────────────────────────────┐
│                        CORE ENGINE  LAYER                       │
│                                                                 │
│   zynox_core/                                                   │
│   Shared business logic, utilities, and system interfaces.      │
│   The single source of truth for application behaviour.         │
│                                                                 │
│   animations · diagnostics · focus · logger · nlp · voice       │
│   notifications · paths · settings · tracking · utilities       │
└──────────────────────────────┬──────────────────────────────────┘
                               │ delegates to
┌──────────────────────────────▼──────────────────────────────────┐
│                     BACKGROUND SERVICES  LAYER                  │
│                                                                 │
│   services/                                                     │
│   Long-running OS-level processes. Operate independently        │
│   of the UI window lifecycle.                                   │
│                                                                 │
│   reminder_service · tracking_service · startup                 │
└─────────────────────────────────────────────────────────────────┘
```

<br/>

**Why this layering matters in practice:**

Working on the Focus UI? You are in `ui/focus.py` and `zynox_core/focus.py`. The reminder system is untouched. Improving the NLP engine? You are in `zynox_core/nlp.py`. The UI layer is irrelevant to your change. Debugging the tracking service? You are in `services/tracking_service.py` and `zynox_core/tracking.py`.

Each module has a clear home. Each layer has defined boundaries. That isn't bureaucracy — it is the thing that makes the project maintainable over time and approachable for contributors who are seeing it for the first time.

<br/>

### Layer Reference

| Layer | Package | Owns |
|---|---|---|
| UI | `ui/` | Rendering, layout, user interaction |
| Core | `zynox_core/` | Business logic, NLP, notifications, tracking, utilities |
| Services | `services/` | Background processes, OS integration, startup hooks |
| Data | `data/` | Persistent local storage — plain JSON, no database |
| Assets | `assets/` | Branding, navigation icons, static resources |

<br/>

---

<br/>

## Folder Structure

```
flux-assist/
│
├── main.py                           # Application entry point
├── requirements.txt                  # Python dependencies
│
├── assets/
│   ├── branding/
│   │   ├── flux_assist_logo.png      # Primary logo
│   │   └── icon.ico                  # Window and taskbar icon
│   ├── icons/                        # Module navigation icons
│   │   ├── home.png
│   │   ├── reminders.png
│   │   ├── focus.png
│   │   ├── performance.png
│   │   ├── screentime.png
│   │   ├── internet.png
│   │   ├── storage.png
│   │   └── assistant.png
│   └── wallpaper/                    # Optional background assets
│
├── build_tools/
│   └── build.bat                     # PyInstaller packaging script
│
├── data/                             # Runtime-generated — never commit this directory
│   ├── reminders.json                # Saved reminders
│   ├── settings.json                 # User preferences
│   ├── usage.json                    # Screen time data
│   └── errors.log                    # Application error log
│
├── services/                         # Background service layer
│   ├── __init__.py
│   ├── reminder_service.py           # Reminder notification daemon
│   ├── tracking_service.py           # Application usage tracker
│   └── startup.py                    # Windows startup registration
│
├── ui/                               # Screen and component layer
│   ├── __init__.py
│   ├── home.py
│   ├── reminders.py
│   ├── focus.py
│   ├── performance.py
│   ├── screentime.py
│   ├── internet.py
│   ├── storage.py
│   └── assistant.py
│
└── zynox_core/                       # Core engine layer
    ├── __init__.py
    ├── animations.py                 # UI transition and animation logic
    ├── diagnostics.py                # System and network diagnostic tools
    ├── focus.py                      # Focus session state management
    ├── logger.py                     # Structured application logging
    ├── nlp.py                        # Natural language processing engine
    ├── notifications.py              # Native Windows notification dispatch
    ├── paths.py                      # Centralised path resolution
    ├── settings.py                   # Settings read / write management
    ├── tracking.py                   # Usage data collection and processing
    ├── utilities.py                  # Shared helper functions
    └── voice.py                      # Voice input handling
```

<br/>

> **Note:** The `data/` directory is generated at runtime and should be added to `.gitignore`. It contains personal data — reminders, usage history, preferences — that should never be committed to version control.

<br/>

---

<br/>

## Built With

Flux Assist is built entirely on well-maintained, open-source Python libraries. No proprietary SDKs, no vendor lock-in, no hidden dependencies.

<br/>

| Library | Version | Purpose |
|---|---|---|
| [Python](https://www.python.org/) | 3.10+ | Language and runtime |
| [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) | Latest | Modern, themeable UI framework |
| [psutil](https://github.com/giampaolo/psutil) | Latest | Cross-platform system metrics |
| [pywin32](https://github.com/mhammond/pywin32) | Latest | Windows API integration, native notifications |
| [SpeechRecognition](https://github.com/Uberi/speech_recognition) | Latest | Voice input for the assistant module |
| [PyInstaller](https://pyinstaller.org/) | Latest | Standalone Windows executable packaging |

<br/>

---

<br/>

## Privacy & Security

Flux Assist handles real personal data — reminders, screen time, system metrics — and that requires being explicit and honest about what happens to it.

<br/>

**What Flux Assist stores locally:**

| File | Contents |
|---|---|
| `data/reminders.json` | Reminders you have created |
| `data/settings.json` | Your preferences and configuration |
| `data/usage.json` | Application usage durations by session |
| `data/errors.log` | Application error output |

<br/>

**What Flux Assist does not do — ever:**

- Transmit any data over the network
- Require a user account of any kind
- Include analytics, telemetry, or crash-reporting pipelines
- Contact external APIs from the assistant module (it is local by default)
- Read file contents, capture screen images, or record audio passively

<br/>

The Internet Diagnostics module makes outbound network requests, but only when you explicitly initiate a diagnostic test, and only to measure connectivity and latency. Nothing about those requests is retained or transmitted elsewhere.

Every file in `data/` is plain JSON. You can open, inspect, edit, or delete any of them at any time with a text editor. Flux Assist regenerates missing files gracefully on next launch — no data is required to run.

> *Privacy in Flux Assist is not a feature toggle. It is an architectural decision made at the design stage.*

<br/>

---

<br/>

## Getting Started

### Prerequisites

Before running Flux Assist, ensure you have:

- **Windows 10 or Windows 11**
- **Python 3.10 or higher** — [Download here](https://www.python.org/downloads/)
- **pip** — included with Python 3.10+

A working microphone is required only if you intend to use voice input in the Assistant module.

---

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/flux-assist.git
cd flux-assist
```

**2. Create a virtual environment** *(strongly recommended)*

Using a virtual environment keeps Flux Assist's dependencies isolated from your system Python installation and prevents version conflicts with other projects.

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Launch Flux Assist**

```bash
python main.py
```

No configuration is required. On first launch, Flux Assist creates the `data/` directory and a default `settings.json` automatically. The application is ready to use immediately.

---

### Building a Standalone Executable

Flux Assist can be packaged into a self-contained Windows executable using PyInstaller. The resulting binary requires no Python installation on the target machine.

**1. Install PyInstaller** *(if not already present)*

```bash
pip install pyinstaller
```

**2. Run the build script**

```bash
build_tools\build.bat
```

The packaged executable will appear in `dist/` once the build completes. To produce a single-file output instead of a directory, add `--onefile` to the PyInstaller command inside `build.bat`.

<br/>

---

<br/>

## Roadmap

The roadmap below reflects genuine development intention — not aspirational marketing. Each item is labelled by its actual status. Priorities shift based on contributor activity and community feedback.

<br/>

### Phase 1 &mdash; Foundation *(current focus)*

| Item | Status |
|---|---|
| Core module framework (all 8 modules) | ✅&nbsp; Complete |
| Background service architecture | ✅&nbsp; Complete |
| Local persistent storage (JSON) | ✅&nbsp; Complete |
| Native Windows notification integration | ✅&nbsp; Complete |
| CustomTkinter UI foundation | ✅&nbsp; Complete |
| Settings panel with per-module configuration | 🔄&nbsp; In progress |
| Improved NLP response quality | 🔄&nbsp; In progress |
| First-run onboarding flow | 🔄&nbsp; In progress |
| `data/` added to `.gitignore` by default | 🔄&nbsp; In progress |

<br/>

### Phase 2 &mdash; Polish

| Item | Status |
|---|---|
| System tray icon with quick-access menu | 📋&nbsp; Planned |
| Dark / light / system theme toggle | 📋&nbsp; Planned |
| Exportable screen time reports (CSV, PDF) | 📋&nbsp; Planned |
| Full keyboard navigation throughout the UI | 📋&nbsp; Planned |
| Screen reader support (accessibility pass) | 📋&nbsp; Planned |
| High-contrast theme option | 📋&nbsp; Planned |
| Auto-update mechanism | 📋&nbsp; Planned |
| Installer wizard (NSIS or Inno Setup) | 📋&nbsp; Planned |

<br/>

### Phase 3 &mdash; Extensibility

| Item | Status |
|---|---|
| Plugin / extension API | 📋&nbsp; Planned |
| Calendar integration for reminders (iCal) | 📋&nbsp; Planned |
| Community theme format and loader | 📋&nbsp; Planned |
| Optional local AI model support for the assistant | 📋&nbsp; Planned |
| Localisation framework (i18n) | 📋&nbsp; Planned |

<br/>

### Long-Term Vision

| Item | Status |
|---|---|
| Cross-platform support — macOS, Linux | 🔭&nbsp; Long-term |
| Privacy-first, self-hosted device sync | 🔭&nbsp; Long-term |
| Community module marketplace | 🔭&nbsp; Long-term |

<br/>

> If a specific item on this roadmap matters to you — or you think something important is missing — [open a Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions). Roadmap priorities are genuinely shaped by community input.

<br/>

---

<br/>

## Known Limitations

Transparency about limitations is more useful than omitting them. Here is an honest list of the current constraints:

- **Windows only.** The notification system and startup registration use Windows-native APIs. Cross-platform support requires rearchitecting those integrations and is a long-term goal, not an imminent one.

- **The NLP assistant is limited in scope.** It understands a reasonable range of productivity-oriented commands but is not a general-purpose language model. It works best for application-specific tasks. Improvements are in progress.

- **No system tray icon yet.** Minimising the window closes the UI. Background services continue running, but there is no visible tray indicator or quick-access menu in this version. This is a planned feature.

- **No auto-update.** Updates must be applied manually by pulling from the repository or downloading a new release. An auto-update mechanism is on the roadmap.

- **Voice input setup can be inconsistent.** `pyaudio` installation on Windows varies by system audio configuration. See [Troubleshooting](#-troubleshooting) if you encounter issues.

- **The `data/` directory is not excluded from version control by default in the initial setup.** Add it to `.gitignore` before committing to avoid accidentally pushing personal data.

<br/>

---

<br/>

## Future Vision

The immediate priority is a stable, polished v1.0 — an application that does exactly what it promises, reliably, without rough edges that require workarounds. That is a higher bar than it sounds, and it is the right one to clear before anything else.

Beyond v1.0, two directions are worth describing honestly.

**Extensibility.** The long-term architecture goal is a first-class plugin API that allows community-built modules to integrate with Flux Assist without modifying the core codebase. A Pomodoro timer. A clipboard manager. A habit tracker. A custom dashboard widget. Modules installed from a curated registry, all operating within the same calm, consistent interface, all respecting the same local-first, no-telemetry contract. The three-layer architecture that exists today is the foundation that makes this possible.

**Accessibility.** Full keyboard navigation, screen reader support, high-contrast themes, and localisation are not items to be added when the "real" features are done. They are planned features, on the roadmap, with the same priority weight as any other. Software should work for everyone who wants to use it.

These are genuine intentions, not feature-list padding. The most effective way to move them forward is to contribute to the foundation that makes them possible.

<br/>

---

<br/>

## Contributing

Flux Assist is built in the open and contributions are genuinely, practically welcomed — not just in the "PRs accepted" sense, but in the "we will review it, discuss it, and help it land" sense.

The codebase is structured so that contributors can work on a specific module without needing to understand the whole system. If you are new to open-source contribution, this project is a reasonable place to start.

<br/>

### Before You Write Code

Read the [Architecture](#-architecture) section. Understand which layer your change belongs to. The distinction matters:

| Your change involves... | Start in... |
|---|---|
| How something looks or behaves in the UI | `ui/` |
| How something works — business logic, data processing | `zynox_core/` |
| A background process or OS-level integration | `services/` |
| Icons, branding, or static assets | `assets/` |

If you're unsure where a change belongs, open a [Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions) before writing code. A short conversation up front is more efficient than restructuring a PR after the fact.

<br/>

### Workflow

**1. Fork the repository**

```bash
git clone https://github.com/YOUR_USERNAME/flux-assist.git
cd flux-assist
```

**2. Create a branch with a clear, descriptive name**

```bash
# Examples:
git checkout -b fix/reminder-notification-timing
git checkout -b feature/system-tray-icon
git checkout -b docs/clarify-installation-steps
git checkout -b refactor/nlp-response-handling
```

| Prefix | Use for |
|---|---|
| `feature/` | New functionality |
| `fix/` | Bug corrections |
| `docs/` | Documentation improvements |
| `refactor/` | Code quality and structure |
| `test/` | Adding or improving tests |
| `chore/` | Build scripts, dependencies, tooling |

**3. Keep your branch focused**

One branch. One concern. If you discover an unrelated issue while working, open a separate issue rather than expanding the scope of your current branch. Focused PRs are reviewed and merged faster.

**4. Verify your changes run cleanly**

```bash
python main.py
```

Confirm that existing functionality is unaffected. If you are adding a new module, describe your manual testing approach in the PR description.

**5. Open a Pull Request against `main`**

Fill in the PR template. A clear, concise description of what changed and why is more valuable to reviewers than a detailed explanation of how. Link any related issues.

<br/>

### Code Standards

- **Style:** Follow [PEP 8](https://peps.python.org/pep-0008/). Use descriptive variable and function names. Prioritise readability. A line that needs a comment to be understood is a line worth rewriting.
- **Comments:** Comment intent, not mechanics. Explain why a block exists — not what it does. The code itself handles the latter.
- **Commit messages:** Imperative mood, present tense. `Fix reminder notification timing` not `Fixed reminder notification timing`.
- **Layer discipline:** Respect the three-layer architecture. UI code does not reach directly into `services/`. Core logic does not import from `ui/`. This separation is the thing that keeps the codebase maintainable.
- **Assets:** New icons should be PNG with a transparent background, consistent in dimension with existing icons in `assets/icons/`.
- **Data files:** Never commit the `data/` directory or its contents. Ensure `data/` is in `.gitignore` before opening a PR.

<br/>

### First-Time Contributors

Issues tagged [`good first issue`](https://github.com/YOUR_USERNAME/flux-assist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) are specifically selected to be approachable without deep familiarity with the codebase. They are real tasks — not busywork — scoped so that a new contributor can make a meaningful change and see it land.

If you want to contribute but aren't sure where to begin, open a [Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions) and describe what interests you. The maintainers are happy to point you toward something concrete.

<br/>

---

<br/>

## Community & Contributions

Flux Assist is a focused project with a long timeline. It is built by a small team with the intention of growing into a community effort — one contribution at a time.

**The most valuable things you can do right now:**

- **Use it and report what breaks.** Real usage surfaces real bugs. A well-written issue report is a genuine contribution.
- **Improve the documentation.** The best documentation is written by people who just learned something and remember exactly what was unclear. If the README confused you, open a PR.
- **Review open PRs.** Code review from people who aren't the author is enormously valuable. You don't need to be a senior developer to catch unclear logic or missing edge cases.
- **Contribute to the NLP module.** `zynox_core/nlp.py` is the area of the codebase with the most room for improvement and the broadest surface area for contribution.
- **Star the repository.** It's a small act but it meaningfully helps with discoverability for developers who might want to contribute or use the project.

There is no contribution too small. A corrected typo in a comment improves the experience of every developer who reads that file after you.

<br/>

---

<br/>

## Troubleshooting

<details>
<summary><strong>&nbsp;Application fails to start — ModuleNotFoundError</strong></summary>
<br/>

Dependencies are missing or installed in the wrong Python environment.

```bash
# Step 1: Activate your virtual environment
venv\Scripts\activate

# Step 2: Reinstall all dependencies
pip install -r requirements.txt

# Step 3: Launch
python main.py
```

If you skipped the virtual environment step, consider creating one. Mixing project dependencies with system-level Python packages causes conflicts that are difficult to trace.

<br/>
</details>

<details>
<summary><strong>&nbsp;Reminders are not triggering</strong></summary>
<br/>

Work through this checklist in order:

1. Check `data/errors.log` for service startup failures
2. Confirm that Windows Focus Assist (Do Not Disturb) is not active — check **Settings → System → Notifications & actions**
3. Verify that Windows notification permissions allow alerts from Python — check **Settings → System → Notifications → Python**
4. Restart the application; the reminder service should reinitialise on launch

<br/>
</details>

<details>
<summary><strong>&nbsp;Screen time data is empty or not updating</strong></summary>
<br/>

The tracking service requires a brief active session before usage data appears.

- Leave Flux Assist running for a few minutes
- Use other applications normally during this time
- Navigate to the Screen Time module and refresh

If `data/usage.json` is missing entirely, Flux Assist will create it automatically on next launch. No manual action is needed.

<br/>
</details>

<details>
<summary><strong>&nbsp;Voice input is not working</strong></summary>
<br/>

Voice input depends on `pyaudio`. On Windows, direct pip installation sometimes fails:

```bash
# If pip install pyaudio fails, try:
pip install pipwin
pipwin install pyaudio
```

Also verify:

- A microphone is selected as the default input device in **Windows Sound Settings**
- Microphone access is granted to Python in **Settings → Privacy → Microphone**
- No other application is holding exclusive access to the microphone

<br/>
</details>

<details>
<summary><strong>&nbsp;Build fails during PyInstaller packaging</strong></summary>
<br/>

Ensure PyInstaller is installed within the same virtual environment as your other dependencies:

```bash
venv\Scripts\activate
pip install pyinstaller
build_tools\build.bat
```

If the build reports missing modules, add them to `build.bat` via the `--hidden-import` flag. Common hidden imports with `pywin32` include `pywintypes` and `win32api`. With `SpeechRecognition`, `speech_recognition` itself sometimes needs to be declared explicitly.

<br/>
</details>

<details>
<summary><strong>&nbsp;The assistant doesn't understand my input</strong></summary>
<br/>

The NLP module is in active development and has a defined scope — it handles productivity-oriented commands rather than general conversation. Try rephrasing your query using simpler, more direct language.

If you have experience with NLP or language model integration and want to improve the assistant, contributions to `zynox_core/nlp.py` are particularly welcome. See [Contributing](#-contributing) for how to get started.

<br/>
</details>

<br/>

---

<br/>

## Reporting Issues

Before opening an issue, please:

1. Check `data/errors.log` for relevant output
2. Search [open issues](https://github.com/YOUR_USERNAME/flux-assist/issues) — the problem may already be documented or resolved
3. Confirm you are running Python 3.10+ on Windows 10 or 11

When filing a report, please include:

- A clear description of what you expected vs. what happened
- Reliable steps to reproduce the issue
- Your Python version (`python --version`) and Windows version
- Relevant output from `data/errors.log`

<br/>

<div align="center">

[Open a Bug Report](https://github.com/YOUR_USERNAME/flux-assist/issues/new?template=bug_report.md) &nbsp;&nbsp;·&nbsp;&nbsp;
[Request a Feature](https://github.com/YOUR_USERNAME/flux-assist/issues/new?template=feature_request.md) &nbsp;&nbsp;·&nbsp;&nbsp;
[Start a Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions)

</div>

<br/>

---

<br/>

## FAQ

<details>
<summary><strong>&nbsp;Does Flux Assist send any data over the internet?</strong></summary>
<br/>

No. All data generated by Flux Assist stays on your machine. The only network activity is in the Internet Diagnostics module, which makes outbound requests solely when you explicitly initiate a test — and only to measure your connection quality.

There is no telemetry. No crash reporting. No usage analytics. No accounts. See [Privacy & Security](#-privacy--security) for the complete breakdown.

<br/>
</details>

<details>
<summary><strong>&nbsp;How much system resource does it use?</strong></summary>
<br/>

Very little. Background services use lightweight polling intervals designed to be negligible on typical hardware. The UI consumes resources only while the window is open. The Performance Monitor module exists partly so you can verify this for yourself with real numbers.

<br/>
</details>

<details>
<summary><strong>&nbsp;Can I use Flux Assist on macOS or Linux?</strong></summary>
<br/>

Not yet. Flux Assist currently depends on Windows-native APIs for notifications (`pywin32`) and startup registration. Cross-platform support requires replacing those integrations and is a long-term roadmap item. If this is something you want to help build, open a Discussion — it's a substantial but achievable contribution.

<br/>
</details>

<details>
<summary><strong>&nbsp;Where exactly is my data stored?</strong></summary>
<br/>

In the `data/` directory within the project folder:

| File | Contents |
|---|---|
| `data/reminders.json` | Your saved reminders |
| `data/settings.json` | Your preferences |
| `data/usage.json` | Screen time tracking data |
| `data/errors.log` | Application error output |

All files are plain JSON or plain text. You can open, edit, back up, or delete them at any time.

<br/>
</details>

<details>
<summary><strong>&nbsp;Can I contribute as a first-time open-source contributor?</strong></summary>
<br/>

Yes, and you're genuinely welcome here. Issues marked [`good first issue`](https://github.com/YOUR_USERNAME/flux-assist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) are scoped specifically for contributors who are new to the codebase or to open-source contribution in general. They are real, meaningful tasks — not busywork.

If you want guidance before picking something up, open a [Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions). The maintainers will point you toward something concrete.

<br/>
</details>

<details>
<summary><strong>&nbsp;Is the project actively maintained?</strong></summary>
<br/>

Yes. See the [commit history](https://github.com/YOUR_USERNAME/flux-assist/commits/main) and the [Development Status](#-development-status) table for an up-to-date picture of progress.

<br/>
</details>

<details>
<summary><strong>&nbsp;Can I use or redistribute Flux Assist commercially?</strong></summary>
<br/>

Yes. Flux Assist is released under the [MIT License](LICENSE), which permits use, modification, and distribution — including in commercial contexts. Attribution is appreciated but not required by the license.

<br/>
</details>

<details>
<summary><strong>&nbsp;Can I fork and build my own version?</strong></summary>
<br/>

Absolutely — that is one of the purposes of releasing this under MIT. If you build something interesting on top of Flux Assist, consider opening a Discussion to share it. The community benefits from seeing what's possible.

<br/>
</details>

<br/>

---

<br/>

## Acknowledgements

Flux Assist stands on the work of people who built excellent, well-documented open-source software.

- **[Tom Schimansky](https://github.com/TomSchimansky)** — for CustomTkinter, which makes modern Python desktop UIs achievable without fighting the framework
- **[Giampaolo Rodolà](https://github.com/giampaolo)** — for psutil, which is the quiet workhorse behind every system metrics tool in Python
- **[Anthony Zhang](https://github.com/Uberi)** — for SpeechRecognition, a library that handles a genuinely complex domain with a clean API
- **[Mark Hammond](https://github.com/mhammond)** — for pywin32, which makes Windows API integration from Python tractable
- **The PyInstaller contributors** — for making Python applications distributable without requiring an installed runtime on the target machine
- Every developer who has written clearly structured, thoughtfully documented open-source code that others could learn from

<br/>

---

<br/>

## License

Flux Assist is released under the **MIT License**.

```
MIT License

Copyright (c) 2024 YOUR_NAME

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

See the [LICENSE](LICENSE) file for the full terms.

<br/>

---

<br/>

<div align="center">

<img
  src="https://via.placeholder.com/48x48/0d1117/4f9cf9?text=FA"
  alt="Flux Assist"
  width="48"
/>

<br/>
<br/>

**Flux Assist** &nbsp;—&nbsp; Built with care. Designed for focus. Open for everyone.

<br/>

*If this project has been useful to you, a&nbsp;⭐&nbsp;on GitHub helps other developers find it.*

<br/>

[Report a Bug](https://github.com/YOUR_USERNAME/flux-assist/issues/new?template=bug_report.md) &nbsp;·&nbsp;
[Request a Feature](https://github.com/YOUR_USERNAME/flux-assist/issues/new?template=feature_request.md) &nbsp;·&nbsp;
[Start a Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions) &nbsp;·&nbsp;
[Read the Wiki](https://github.com/YOUR_USERNAME/flux-assist/wiki)

<br/>
<br/>

---

<sub>Flux Assist is an independent open-source project, not affiliated with any commercial entity.</sub><br/>
<sub>All data generated by Flux Assist remains on your machine.</sub><br/>
<sub>Made with Python &nbsp;·&nbsp; Windows &nbsp;·&nbsp; CustomTkinter</sub>

<br/>

</div>
