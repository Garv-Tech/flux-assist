# Contributing to Flux Assist

Thank you for taking the time to read this. Every contribution to Flux Assist —
whether it is a bug report, a documentation fix, a new feature, or a question
that improves the clarity of this guide — is genuinely appreciated.

This document exists to make contributing as straightforward as possible. It
covers the development workflow, code standards, branch conventions, and the
kind of contributions that are most useful right now. Read it once before
opening a PR and the process will be significantly smoother for everyone.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Before You Start](#before-you-start)
- [How to Contribute](#how-to-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Requesting Features](#requesting-features)
  - [Improving Documentation](#improving-documentation)
  - [Contributing Code](#contributing-code)
- [Development Setup](#development-setup)
- [Architecture Overview](#architecture-overview)
- [Branch Naming](#branch-naming)
- [Commit Messages](#commit-messages)
- [Code Standards](#code-standards)
- [Pull Request Process](#pull-request-process)
- [First-Time Contributors](#first-time-contributors)
- [What We Are Not Looking For](#what-we-are-not-looking-for)
- [Getting Help](#getting-help)

---

## Code of Conduct

This project is built on a simple expectation: everyone who participates —
contributors, reviewers, users reporting bugs — treats others with basic
respect. Dismissive, hostile, or exclusionary behaviour is not welcome here,
regardless of experience level or seniority.

If you observe behaviour that does not meet this standard, please contact the
maintainers directly.

---

## Before You Start

A few minutes of preparation before writing code saves hours of back-and-forth
during review.

**Check existing issues and PRs first.**
The change you are planning may already be in progress, already been discussed
and declined, or have context that will shape how you approach it. A quick
search through [open issues](https://github.com/YOUR_USERNAME/flux-assist/issues)
and [open PRs](https://github.com/YOUR_USERNAME/flux-assist/pulls) takes two
minutes.

**For significant changes, open a Discussion before writing code.**
If you are planning a new module, a refactor of a core system, or anything
that touches multiple files across multiple layers, open a
[Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions) first.
Describe what you want to change and why. This is not gatekeeping — it is the
fastest path to a merged contribution, because it aligns expectations before
any code is written.

**For bug fixes and small improvements, go ahead.**
A focused fix does not need prior discussion. Pick it up, fix it, and open a PR.

---

## How to Contribute

### Reporting Bugs

Use the [Bug Report template](.github/ISSUE_TEMPLATE/bug_report.md) when filing
a bug. A good bug report includes:

- A clear description of what you expected vs. what actually happened
- Reliable steps to reproduce the issue
- Your Python version (`python --version`) and Windows version
- Relevant output from `data/errors.log`

The more reproducible and specific a report is, the faster it gets resolved.
Vague reports ("it crashed") take significantly longer to investigate.

### Requesting Features

Use the [Feature Request template](.github/ISSUE_TEMPLATE/feature_request.md).
Describe the problem you are trying to solve rather than jumping straight to
a proposed solution — the best implementation often looks different from the
first idea, and explaining the underlying need gives the community room to
improve on it.

### Improving Documentation

Documentation contributions are among the most immediately useful things you
can do. If something in the README confused you, if an installation step was
unclear, or if the architecture description does not match the code — those are
real problems worth fixing.

Documentation PRs do not require an issue first. Open the PR directly with a
clear title and a one-sentence description of what was unclear and how you
improved it.

### Contributing Code

The workflow is:

1. Fork the repository
2. Create a branch
3. Write your change
4. Verify it works
5. Open a pull request

The details of each step are in [Contributing Code](#development-setup) below.

---

## Development Setup

**1. Fork and clone**

```bash
git clone https://github.com/YOUR_USERNAME/flux-assist.git
cd flux-assist
```

**2. Create a virtual environment**

Using a virtual environment is strongly recommended. It isolates Flux Assist's
dependencies from your system Python and prevents version conflicts.

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Verify the setup runs**

```bash
python main.py
```

If the application launches without errors, your development environment is
ready.

---

## Architecture Overview

Understanding which layer your change belongs to is the most important piece
of orientation before writing any code.

```
ui/           Screen rendering, layouts, user interaction.
              Renders state — does not own it.

zynox_core/   Shared business logic, utilities, NLP, notifications,
              settings, tracking, animations, diagnostics.
              The single source of truth for application behaviour.

services/     Long-running background processes. Reminder daemon,
              usage tracker, startup registration.
              Operates independently of the UI window lifecycle.

data/         Runtime-generated local storage. JSON files only.
              Never commit this directory.

assets/       Branding, navigation icons, static resources.
```

The rule is simple: **UI code does not reach into `services/` directly.
Core logic does not import from `ui/`.** This separation is what keeps the
codebase maintainable and individual modules understandable in isolation.

If you are unsure which layer a change belongs to, open a
[Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions) and ask.

---

## Branch Naming

Branch names should be lowercase, hyphen-separated, and immediately descriptive.

| Prefix | Use for | Example |
|---|---|---|
| `feature/` | New functionality | `feature/system-tray-icon` |
| `fix/` | Bug corrections | `fix/reminder-notification-timing` |
| `docs/` | Documentation changes | `docs/clarify-installation-steps` |
| `refactor/` | Code quality, structure | `refactor/nlp-response-handling` |
| `test/` | Adding or improving tests | `test/tracking-service-unit` |
| `chore/` | Build scripts, dependencies, tooling | `chore/update-pyinstaller-flags` |

Avoid generic names like `fix-bug`, `update`, or `patch`. The branch name
should be specific enough to describe the change without reading the diff.

---

## Commit Messages

Follow the **imperative mood, present tense** convention. Write commit messages
as if completing the sentence: *"This commit will..."*

**Good:**
```
Fix reminder notification timing on Windows 11
Add keyboard shortcut for focus session toggle
Improve NLP response handling for ambiguous queries
Update installation instructions for pyaudio on Windows
```

**Avoid:**
```
Fixed notification bug
Various improvements
WIP
Stuff
```

Each commit should represent a single logical change. If you find yourself
writing "and" in a commit message, consider whether it should be two commits.

---

## Code Standards

**Style**

Follow [PEP 8](https://peps.python.org/pep-0008/). Use descriptive names for
variables, functions, and classes. A name that requires a comment to understand
is a name worth reconsidering.

Maximum line length: **100 characters**.

**Comments**

Comment intent, not mechanics. Explain *why* a block of code exists — not what
it does. The code itself communicates the latter. The comment communicates the
reasoning that isn't visible in the code.

```python
# Good: explains why
# Polling interval is 2s rather than 1s to avoid visible CPU spikes
# in the Performance Monitor while the monitor is open
interval = 2.0

# Unnecessary: restates the code
# Set interval to 2.0
interval = 2.0
```

**New modules**

If you are adding a new UI screen, place it in `ui/` and follow the structure
of an existing module (e.g., `ui/focus.py`). If the module requires shared
logic, business logic belongs in `zynox_core/`, not in the UI file itself.

**Icons**

New navigation icons should be:
- PNG format
- Transparent background
- Consistent in dimensions with existing icons in `assets/icons/`

**Data files**

Never commit the `data/` directory. Ensure it is listed in `.gitignore` before
opening a PR. This directory contains personal data — reminders, usage history,
preferences — that should never be version-controlled.

**Dependencies**

Do not add new dependencies without prior discussion. Every new library is a
maintenance burden and a potential compatibility constraint. If you believe a
new dependency is justified, describe the reasoning in your PR.

---

## Pull Request Process

**Before opening a PR:**

- [ ] The application launches and runs without errors (`python main.py`)
- [ ] Existing functionality is unaffected by your change
- [ ] `data/` is excluded from the diff
- [ ] Your branch is up to date with `main`
- [ ] Commit messages follow the conventions above

**Opening the PR:**

- Target the `main` branch
- Use a clear, specific title that describes the change
- Fill in the PR description: what changed, why, and how you verified it
- Link any related issues using `Closes #123` or `Related to #123`

**During review:**

- Reviews are intended to improve the contribution, not to block it
- If a reviewer asks for changes, respond to every comment before requesting
  a re-review
- If you disagree with a suggestion, explain your reasoning — that is a valid
  and useful response
- Keep the PR open until the reviewer marks it as approved; do not merge your
  own PRs

**After approval:**

A maintainer will merge your PR. Squash merging is used by default to keep the
commit history readable.

---

## First-Time Contributors

If this is your first open-source contribution, welcome. The process can feel
opaque at first, but it is straightforward once you have been through it once.

Start with issues tagged
[`good first issue`](https://github.com/YOUR_USERNAME/flux-assist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
These are scoped specifically to be approachable without deep familiarity with
the codebase. They are real, meaningful tasks — not placeholder issues created
to give newcomers something to do.

If you pick up a `good first issue` and get stuck, comment on the issue. The
maintainers will help. That is part of the point.

A few things that often catch first-time contributors off guard:

- **Fork, then clone your fork** — not the upstream repository directly
- **Create a branch before making any changes** — commits to `main` cannot be
  submitted as a PR
- **One PR per issue** — do not bundle multiple unrelated changes into a single
  pull request

---

## What We Are Not Looking For

To save everyone time, a short list of contributions that are unlikely to be
merged without prior discussion:

- **Large refactors without prior alignment.** Restructuring a core module is
  a significant change that needs discussion before implementation.
- **New dependencies added without justification.** Every library added is a
  maintenance burden. Explain why the existing standard library or current
  dependencies cannot solve the problem.
- **UI changes that contradict the design philosophy.** Flux Assist is
  intentionally calm and minimal. PRs that add aggressive animations, intrusive
  notifications, or visual clutter are unlikely to be merged.
- **Features that require internet connectivity or external accounts.** The
  local-first commitment is architectural, not optional.
- **Reformatting PRs that mix style changes with functional changes.** If you
  want to clean up formatting, open a dedicated PR for it.

None of these are hard rules that can never be revisited — but they represent
the default position, and overriding them requires a prior conversation.

---

## Getting Help

**Not sure where a change belongs?**
Open a [Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions).

**Found a bug but not sure if it is a bug?**
Open a [Discussion](https://github.com/YOUR_USERNAME/flux-assist/discussions)
or file an [issue](https://github.com/YOUR_USERNAME/flux-assist/issues) — both
are fine.

**Want to contribute but don't know where to start?**
Check [`good first issue`](https://github.com/YOUR_USERNAME/flux-assist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22),
or open a Discussion and describe your interests and experience level. The
maintainers will point you toward something concrete.

**Something in this document is unclear or wrong?**
Open a PR to fix it. Contributing to the contributor guide is itself a
contribution.

---

*Thank you for contributing to Flux Assist.*
*Good software is built by people who care about the details — and you clearly do.*
