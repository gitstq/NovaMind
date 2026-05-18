#!/usr/bin/env python3
"""
Plugin System - Extensible plugin architecture for NovaMind
插件系统 - NovaMind可扩展插件架构
"""

import importlib
import importlib.util
import os
import sys
from datetime import datetime


class Plugin:
    """Base plugin class."""

    name = "base_plugin"
    description = "Base NovaMind plugin"
    version = "1.0.0"

    def __init__(self, config=None):
        self.config = config or {}

    def execute(self, *args, **kwargs):
        raise NotImplementedError

    def info(self):
        return {
            "name": self.name,
            "description": self.description,
            "version": self.version,
        }


class PluginManager:
    """Manages NovaMind plugins."""

    def __init__(self, plugin_dir=None):
        """Initialize plugin manager."""
        if plugin_dir is None:
            plugin_dir = os.path.join(os.path.expanduser("~/.novamind"), "plugins")
        self.plugin_dir = plugin_dir
        self.plugins = {}
        os.makedirs(self.plugin_dir, exist_ok=True)

    def register(self, plugin_instance):
        """Register a plugin instance."""
        self.plugins[plugin_instance.name] = plugin_instance

    def unregister(self, name):
        """Unregister a plugin by name."""
        if name in self.plugins:
            del self.plugins[name]
            return True
        return False

    def get_plugin(self, name):
        """Get a plugin by name."""
        return self.plugins.get(name)

    def list_plugins(self):
        """List all registered plugins."""
        return [p.info() for p in self.plugins.values()]

    def execute_plugin(self, name, *args, **kwargs):
        """Execute a plugin by name."""
        plugin = self.plugins.get(name)
        if not plugin:
            raise ValueError(f"Plugin not found: {name}")
        return plugin.execute(*args, **kwargs)

    def load_plugins_from_dir(self):
        """Load all plugins from the plugin directory."""
        if not os.path.exists(self.plugin_dir):
            return

        for filename in os.listdir(self.plugin_dir):
            if filename.endswith("_plugin.py"):
                filepath = os.path.join(self.plugin_dir, filename)
                try:
                    spec = importlib.util.spec_from_file_location(filename[:-3], filepath)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    # Look for Plugin subclasses
                    for attr_name in dir(module):
                        attr = getattr(module, attr_name)
                        if (isinstance(attr, type) and issubclass(attr, Plugin)
                                and attr is not Plugin and hasattr(attr, 'name')):
                            instance = attr()
                            self.register(instance)
                except Exception as e:
                    print(f"⚠️ Failed to load plugin {filename}: {e}", file=sys.stderr)
