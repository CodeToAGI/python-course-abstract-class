# CodeToAGI — Episode 23 Challenge
## ABC & Protocol: Logger Plugin System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://python.org)
[![mypy](https://img.shields.io/badge/mypy-strict%20%E2%9C%94-brightgreen)](https://mypy-lang.org)
[![YouTube](https://img.shields.io/badge/CodeToAGI-YouTube-red?logo=youtube)](https://youtube.com/@CodeToAGI)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **Part of the free Python → Agentic AI series by Mahaz Abbasi**
> 📺 Watch Episode 23 → [Python ABC & Protocol Tutorial](https://youtube.com/@CodeToAGI)

---

## 📌 What You'll Build

A **fully typed Logger plugin system** that uses:

| Concept | Where It's Used |
|---|---|
| `ABC` + `abstractmethod` | `Logger` base class — enforces `log()` and `get_logs()` |
| `Protocol` | `Formatter` interface — structural, no inheritance needed |
| `@runtime_checkable` | `isinstance(obj, Formatter)` at runtime |
| `mypy --strict` | Zero type errors across the whole file |

---

## 🗂️ File Structure

```
ep23-challenge/
│
├── challenge_ep23.py      ← Full solution (run this)
├── README.md              ← This file
└── demo.log               ← Created at runtime by FileLogger (auto-deleted)
```

---

## ⚡ Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/CodeToAGI/ep23-challenge.git
cd ep23-challenge
```

### 2. Install dependencies

```bash
pip install mypy
```

> No other dependencies — uses only Python standard library.

### 3. Run the solution

```bash
python challenge_ep23.py
```

**Expected output:**

```
────────────────────────────────────────────────────────────
  STEP 3 — Logger subclasses
────────────────────────────────────────────────────────────

────────────────────────────────────────────────────────────
  STEP 5 — process(logger, formatter, message)
────────────────────────────────────────────────────────────

  → ConsoleLogger + PlainFormatter:
[2026-06-12 10:30:00] CONSOLE | [PLAIN] Server started on port 8080

  → ConsoleLogger + JsonFormatter:
[2026-06-12 10:30:00] CONSOLE | {"timestamp": "...", "message": "User login: alice@example.com", "format": "json"}

  → ConsoleLogger + UpperCaseFormatter:
[2026-06-12 10:30:00] CONSOLE | [UPPER] CRITICAL ERROR IN PAYMENT MODULE

  → FileLogger + JsonFormatter:
(written silently to demo.log)

────────────────────────────────────────────────────────────
  STEP 6 — isinstance() with @runtime_checkable Formatter
────────────────────────────────────────────────────────────

  ✅  PlainFormatter        IS     a Formatter (has .format)
  ✅  JsonFormatter         IS     a Formatter (has .format)
  ✅  UpperCaseFormatter    IS     a Formatter (has .format)
  ❌  ConsoleLogger         is NOT a Formatter
  ❌  FileLogger            is NOT a Formatter
  ❌  str                   is NOT a Formatter

  TypeError raised (expected): Can't instantiate abstract class Logger ...
  ✅  ABC contract enforced correctly
```

### 4. Run mypy (strict mode)

```bash
mypy --strict challenge_ep23.py
```

**Expected:**

```
Success: no issues found in 1 source file
```

---

## 🧱 Architecture Overview

```
                    ┌─────────────────────────────────┐
                    │           Logger  (ABC)          │
                    │  + _timestamp() → str  [shared]  │
                    │  + log(msg)     [abstractmethod] │
                    │  + get_logs()   [abstractmethod] │
                    └──────────────┬──────────────────┘
                                   │  inherits
               ┌───────────────────┼───────────────────┐
               ▼                                       ▼
     ┌──────────────────┐                  ┌──────────────────┐
     │  ConsoleLogger   │                  │   FileLogger     │
     │  logs to stdout  │                  │  logs to .log    │
     │  + memory list   │                  │  + memory list   │
     └──────────────────┘                  └──────────────────┘


                    ┌─────────────────────────────────┐
                    │       Formatter (Protocol)       │
                    │  @runtime_checkable              │
                    │  + format(msg) → str             │
                    └──────────────┬──────────────────┘
                                   │  structural — no inheritance
               ┌───────────────────┼───────────────────┐
               ▼                   ▼                   ▼
     ┌────────────────┐  ┌──────────────────┐  ┌──────────────────┐
     │ PlainFormatter │  │  JsonFormatter   │  │UpperCaseFormatter│
     │ [PLAIN] prefix │  │  JSON + timestamp│  │  .upper() output │
     └────────────────┘  └──────────────────┘  └──────────────────┘


                    ┌─────────────────────────────────────────┐
                    │  process(logger: Logger,                 │
                    │          formatter: Formatter,           │
                    │          message: str) → None            │
                    │                                         │
                    │  formatted = formatter.format(message)  │
                    │  logger.log(formatted)                  │
                    └─────────────────────────────────────────┘
```

---

## 🔑 Key Concepts Demonstrated

### ABC enforces at instantiation time
```python
# Logger is abstract — cannot instantiate directly
logger = Logger()   # ← TypeError immediately ✅
```

### Protocol is structural — no inheritance needed
```python
# PlainFormatter never inherits from Formatter
# but it QUALIFIES because it has .format()
class PlainFormatter:
    def format(self, message: str) -> str:
        return f"[PLAIN] {message}"

isinstance(PlainFormatter(), Formatter)  # → True ✅
```

### ABC vs Protocol — side by side
```python
# ABC  → nominal:   must explicitly inherit
class MyLogger(Logger): ...          # ← required

# Protocol → structural: just have the right method
class AnyFormatter:
    def format(self, msg: str) -> str: ...   # ← that's enough
```

### @runtime_checkable — method existence only
```python
@runtime_checkable
class Formatter(Protocol):
    def format(self, message: str) -> str: ...

# isinstance checks that .format EXISTS — not its signature
# Use mypy for full signature validation
isinstance(obj, Formatter)  # ← runtime check ✅
```

---

## 🎯 Your Challenge Extension Ideas

Want to go further? Try these additions:

| Level | Extension |
|---|---|
| ⭐ Easy | Add a `MarkdownFormatter` that wraps messages in `**bold**` |
| ⭐⭐ Medium | Add a `DatabaseLogger` that writes to SQLite via `sqlite3` |
| ⭐⭐⭐ Hard | Add a `LogLevel` enum and filter by severity in `get_logs()` |
| ⭐⭐⭐⭐ Expert | Build a `LogPipeline` that chains multiple Formatters before logging |

---

## 📚 Full Episode Series

| Episode | Topic | Link |
|---|---|---|
| EP 19 | Context Managers | Coming soon |
| EP 20 | Testing with pytest | Coming soon |
| EP 21 | Type Hints | Coming soon |
| EP 22 | Dataclasses | Coming soon |
| **EP 23** | **ABC & Protocol** ← you are here | [Watch](https://youtube.com/@CodeToAGI) |
| EP 24 | Decorators Deep Dive | Coming soon |
| EP 25 | Async Python | Coming soon |

---

## 💬 Share Your Solution

Drop your code in the **YouTube comments** on Episode 23.

Include:
1. Your `Logger` subclass(es)
2. Your `Formatter` implementation(s)
3. The output of `mypy --strict your_file.py`

**Mahaz reads and replies to every comment.**

---

## 📄 License

MIT — free to use, modify, and share.

---

<div align="center">
  <strong>@CodeToAGI · Mahaz Abbasi</strong><br>
  Python → Agentic AI · Free · Every Day
</div>
