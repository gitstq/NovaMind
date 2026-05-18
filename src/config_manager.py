#!/usr/bin/env python3
"""
Configuration Manager - Manages NovaMind settings
配置管理器 - 管理NovaMind设置
"""

import json
import os
import sys
from datetime import datetime


class ConfigManager:
    """Manages NovaMind configuration with file-based persistence."""

    DEFAULT_CONFIG = {
        "default_model": "openai",
        "openai_api_key": "",
        "openai_base_url": "https://api.openai.com/v1",
        "openai_model": "gpt-4o-mini",
        "anthropic_api_key": "",
        "anthropic_model": "claude-sonnet-4-20250514",
        "deepseek_api_key": "",
        "deepseek_base_url": "https://api.deepseek.com/v1",
        "deepseek_model": "deepseek-chat",
        "ollama_base_url": "http://localhost:11434",
        "ollama_model": "llama3",
        "theme": "dark",
        "max_history": 100,
        "export_dir": "./exports",
        "data_dir": "./novamind_data",
        "language": "en",
        "auto_save": True,
        "search_min_score": 0.1,
    }

    def __init__(self, config_path=None):
        """Initialize config manager."""
        if config_path is None:
            config_dir = os.path.expanduser("~/.novamind")
            os.makedirs(config_dir, exist_ok=True)
            config_path = os.path.join(config_dir, "config.json")
        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self):
        """Load configuration from file."""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    merged = {**self.DEFAULT_CONFIG, **loaded}
                    return merged
            except (json.JSONDecodeError, IOError):
                pass
        return dict(self.DEFAULT_CONFIG)

    def _save_config(self):
        """Save configuration to file."""
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"⚠️ Failed to save config: {e}", file=sys.stderr)

    def get(self, key, default=None):
        """Get a configuration value."""
        return self.config.get(key, default)

    def set(self, key, value):
        """Set a configuration value."""
        # Auto-convert types
        if value.lower() == "true":
            value = True
        elif value.lower() == "false":
            value = False
        elif value.isdigit():
            value = int(value)
        else:
            try:
                value = float(value)
            except ValueError:
                pass
        self.config[key] = value
        self._save_config()

    def show_all(self):
        """Display all configuration values."""
        print("=" * 60)
        print("🧠 NovaMind Configuration")
        print("=" * 60)
        # Group by category
        categories = {
            "🤖 AI Models": ["default_model", "openai_model", "anthropic_model",
                            "deepseek_model", "ollama_model"],
            "🔑 API Keys": ["openai_api_key", "anthropic_api_key", "deepseek_api_key"],
            "🌐 API URLs": ["openai_base_url", "anthropic_base_url" if "anthropic_base_url" in self.config else "",
                           "deepseek_base_url", "ollama_base_url"],
            "🎨 Appearance": ["theme", "language"],
            "⚙️ Behavior": ["max_history", "auto_save", "search_min_score"],
            "📁 Paths": ["export_dir", "data_dir"],
        }

        # Mask API keys for security
        for cat_name, keys in categories.items():
            print(f"\n{cat_name}:")
            for key in keys:
                if not key or key not in self.config:
                    continue
                val = self.config[key]
                if "api_key" in key and val:
                    masked = val[:8] + "..." + val[-4:] if len(val) > 12 else "***"
                    print(f"  {key}: {masked}")
                else:
                    print(f"  {key}: {val}")
        print()
