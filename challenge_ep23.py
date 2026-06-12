"""
╔══════════════════════════════════════════════════════════════════════╗
║  CodeToAGI — Episode 23 Challenge Solution                           ║
║  Topic   : ABC & Protocol — Logger Plugin System                     ║
║  Author  : Mahaz Abbasi  (@CodeToAGI)                                ║
║  YouTube : https://youtube.com/@CodeToAGI                            ║
╠══════════════════════════════════════════════════════════════════════╣
║  Run:   python challenge_ep23.py                                     ║
║  Types: mypy --strict challenge_ep23.py   →  0 errors                ║
╚══════════════════════════════════════════════════════════════════════╝

CHALLENGE RECAP (from the video):
──────────────────────────────────
Step 1 — Logger ABC      : log(msg) + get_logs() → List[str]
Step 2 — Formatter Protocol: format(msg) → str
Step 3 — ConsoleLogger + FileLogger  (inherit Logger)
Step 4 — JsonFormatter + PlainFormatter  (no inheritance — structural)
Step 5 — process(logger, formatter) → logs a formatted message
Step 6 — @runtime_checkable on Formatter + isinstance check
"""

from __future__ import annotations

import json
import os
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Protocol, runtime_checkable


# ══════════════════════════════════════════════════════════════════════
#  STEP 1 — Logger ABC
#  Any class that wants to be a Logger MUST inherit this AND implement
#  both abstract methods.  If it forgets either → TypeError at init.
# ══════════════════════════════════════════════════════════════════════

class Logger(ABC):
    """Abstract base class that defines the Logger contract."""

    # ── concrete shared helper ──────────────────────────────────────
    def _timestamp(self) -> str:
        """Return a formatted timestamp string — shared by all subclasses."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ── abstract — every subclass MUST implement these ──────────────
    @abstractmethod
    def log(self, message: str) -> None:
        """Record a single message."""
        ...

    @abstractmethod
    def get_logs(self) -> List[str]:
        """Return all recorded messages as a list of strings."""
        ...


# ══════════════════════════════════════════════════════════════════════
#  STEP 2 — Formatter Protocol  (structural — no inheritance needed)
#  @runtime_checkable lets us use isinstance() at runtime.
#  NOTE: isinstance only checks method EXISTENCE, not signature.
#        Use mypy for full signature validation.
# ══════════════════════════════════════════════════════════════════════

@runtime_checkable
class Formatter(Protocol):
    """Structural interface: anything with .format(msg) qualifies."""

    def format(self, message: str) -> str:
        """Transform a raw message string into a formatted output string."""
        ...


# ══════════════════════════════════════════════════════════════════════
#  STEP 3 — Logger Implementations
# ══════════════════════════════════════════════════════════════════════

class ConsoleLogger(Logger):
    """
    Logs messages to stdout and keeps them in memory.
    Inherits from Logger — must implement log() and get_logs().
    """

    def __init__(self) -> None:
        self._entries: List[str] = []

    def log(self, message: str) -> None:
        entry = f"[{self._timestamp()}] CONSOLE | {message}"
        self._entries.append(entry)
        print(entry)

    def get_logs(self) -> List[str]:
        return list(self._entries)


class FileLogger(Logger):
    """
    Logs messages to a text file and keeps them in memory.
    Inherits from Logger — must implement log() and get_logs().
    """

    def __init__(self, filepath: str = "app.log") -> None:
        self._filepath = filepath
        self._entries: List[str] = []

    def log(self, message: str) -> None:
        entry = f"[{self._timestamp()}] FILE | {message}"
        self._entries.append(entry)
        with open(self._filepath, "a", encoding="utf-8") as fh:
            fh.write(entry + "\n")

    def get_logs(self) -> List[str]:
        return list(self._entries)

    def clear_file(self) -> None:
        """Remove the log file — utility method, not part of the contract."""
        if os.path.exists(self._filepath):
            os.remove(self._filepath)


# ══════════════════════════════════════════════════════════════════════
#  STEP 4 — Formatter Implementations
#  These do NOT inherit from Formatter — they just have a .format() method.
#  That is structural subtyping: if it has the right shape, it qualifies.
# ══════════════════════════════════════════════════════════════════════

class PlainFormatter:
    """
    Wraps the message with a simple prefix.
    No inheritance — qualifies as Formatter structurally.
    """

    def format(self, message: str) -> str:
        return f"[PLAIN] {message}"


class JsonFormatter:
    """
    Wraps the message as a JSON object with a timestamp field.
    No inheritance — qualifies as Formatter structurally.
    """

    def format(self, message: str) -> str:
        payload = {
            "timestamp": datetime.now().isoformat(),
            "message": message,
            "format": "json",
        }
        return json.dumps(payload)


class UpperCaseFormatter:
    """
    BONUS: Converts the message to uppercase.
    Demonstrates that any class with .format() qualifies — even 3rd-party ones.
    """

    def format(self, message: str) -> str:
        return f"[UPPER] {message.upper()}"


# ══════════════════════════════════════════════════════════════════════
#  STEP 5 — process() function
#  Accepts a Logger (nominal — must inherit) and a Formatter (structural).
#  mypy validates both parameter types statically.
# ══════════════════════════════════════════════════════════════════════

def process(logger: Logger, formatter: Formatter, message: str) -> None:
    """
    Format a message using the Formatter, then record it via the Logger.
    Works with any Logger subclass and any structurally-compatible Formatter.
    """
    formatted = formatter.format(message)
    logger.log(formatted)


# ══════════════════════════════════════════════════════════════════════
#  STEP 6 — isinstance() with @runtime_checkable
# ══════════════════════════════════════════════════════════════════════

def check_formatter(obj: object) -> None:
    """Demonstrate runtime Protocol checking."""
    if isinstance(obj, Formatter):
        print(f"  ✅  {type(obj).__name__:20s} IS     a Formatter (has .format)")
    else:
        print(f"  ❌  {type(obj).__name__:20s} is NOT a Formatter")


# ══════════════════════════════════════════════════════════════════════
#  DEMO — run all steps
# ══════════════════════════════════════════════════════════════════════

def main() -> None:
    separator = "─" * 60

    # ── Step 3 demo: Logger subclasses ─────────────────────────────
    print("\n" + separator)
    print("  STEP 3 — Logger subclasses")
    print(separator)

    console = ConsoleLogger()
    file_log = FileLogger("demo.log")

    # ── Step 5 demo: process() with different combos ────────────────
    print("\n" + separator)
    print("  STEP 5 — process(logger, formatter, message)")
    print(separator)

    plain = PlainFormatter()
    jsonfmt = JsonFormatter()
    upper = UpperCaseFormatter()

    print("\n  → ConsoleLogger + PlainFormatter:")
    process(console, plain, "Server started on port 8080")

    print("\n  → ConsoleLogger + JsonFormatter:")
    process(console, jsonfmt, "User login: alice@example.com")

    print("\n  → ConsoleLogger + UpperCaseFormatter:")
    process(console, upper, "critical error in payment module")

    print("\n  → FileLogger + JsonFormatter:")
    process(file_log, jsonfmt, "Database connection established")

    # ── get_logs demo ───────────────────────────────────────────────
    print("\n" + separator)
    print("  ConsoleLogger.get_logs()  →  all entries in memory")
    print(separator)
    for entry in console.get_logs():
        print(f"  {entry}")

    # ── Step 6 demo: isinstance with @runtime_checkable ────────────
    print("\n" + separator)
    print("  STEP 6 — isinstance() with @runtime_checkable Formatter")
    print(separator)
    print()
    check_formatter(plain)           # ✅ has .format()
    check_formatter(jsonfmt)         # ✅ has .format()
    check_formatter(upper)           # ✅ has .format()
    check_formatter(console)         # ❌ no .format()
    check_formatter(file_log)        # ❌ no .format()
    check_formatter("just a string") # ❌ no .format()

    # ── ABC enforcement demo ────────────────────────────────────────
    print("\n" + separator)
    print("  ABC enforcement — try to instantiate Logger directly")
    print(separator)
    try:
        bad: Logger = Logger()  # type: ignore[abstract]
        bad.log("should not reach here")
    except TypeError as e:
        print(f"\n  TypeError raised (expected): {e}")
        print("  ✅  ABC contract enforced correctly\n")

    # ── Cleanup ─────────────────────────────────────────────────────
    file_log.clear_file()

    print(separator)
    print("  ✅  All steps complete — run: mypy --strict challenge_ep23.py")
    print(separator + "\n")


if __name__ == "__main__":
    main()
