#!/usr/bin/env python3
"""
Utility functions for NovaMind
NovaMind 工具函数集
"""

import hashlib
import os
import re
import sys
import time
from datetime import datetime, timedelta


def format_file_size(size_bytes):
    """Format file size in human-readable format."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def format_duration(seconds):
    """Format duration in human-readable format."""
    if seconds < 1:
        return f"{seconds * 1000:.0f}ms"
    elif seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}m {secs}s"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours}h {minutes}m"


def generate_id(prefix=""):
    """Generate a short unique ID."""
    import uuid
    uid = str(uuid.uuid4())[:8]
    return f"{prefix}{uid}" if prefix else uid


def compute_hash(text):
    """Compute SHA-256 hash of text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def truncate_text(text, max_length=100, suffix="..."):
    """Truncate text to max length."""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def count_tokens_estimate(text):
    """Estimate token count for text (rough approximation)."""
    # Rough estimate: ~4 characters per token for English, ~2 for CJK
    cjk_count = len(re.findall(r'[\u4e00-\u9fff]', text))
    other_count = len(text) - cjk_count
    return int(cjk_count / 2 + other_count / 4)


def ensure_dir(path):
    """Ensure directory exists."""
    os.makedirs(path, exist_ok=True)
    return path


def timestamp():
    """Get current ISO format timestamp."""
    return datetime.now().isoformat()


def time_ago(dt_str):
    """Get human-readable time ago string."""
    try:
        dt = datetime.fromisoformat(dt_str)
        now = datetime.now()
        delta = now - dt

        if delta < timedelta(seconds=60):
            return "just now"
        elif delta < timedelta(hours=1):
            return f"{int(delta.seconds / 60)}m ago"
        elif delta < timedelta(days=1):
            return f"{int(delta.seconds / 3600)}h ago"
        elif delta < timedelta(days=30):
            return f"{delta.days}d ago"
        else:
            return dt.strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        return dt_str


def print_banner():
    """Print NovaMind ASCII banner."""
    banner = f"""
    ╔═══════════════════════════════════════════════════╗
    ║                                                   ║
    ║   🧠 NovaMind v1.0.0                              ║
    ║   Lightweight AI Personal Super Intelligence      ║
    ║                                                   ║
    ║   Zero Dependencies • Privacy First • Multi-Model ║
    ║                                                   ║
    ╚═══════════════════════════════════════════════════╝
    """
    print(banner)


def spinner_animation(message="Processing", duration=0.1):
    """Simple spinner animation context manager."""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    return _Spinner(frames, message)


class _Spinner:
    """Simple terminal spinner."""

    def __init__(self, frames, message):
        self.frames = frames
        self.message = message
        self.index = 0
        self.active = False

    def __enter__(self):
        self.active = True
        return self

    def __exit__(self, *args):
        self.active = False
        print(f"\r{' ' * (len(self.message) + 10)}\r", end="")

    def tick(self):
        """Advance spinner one frame."""
        if self.active:
            frame = self.frames[self.index % len(self.frames)]
            print(f"\r  {frame} {self.message}...", end="", flush=True)
            self.index += 1
