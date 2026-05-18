#!/usr/bin/env python3
"""
Unit tests for NovaMind
"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestConfigManager(unittest.TestCase):
    """Test configuration manager."""

    def test_default_config(self):
        from src.config_manager import ConfigManager
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            cm = ConfigManager(config_path=f.name)
        self.assertIsNotNone(cm.get("default_model"))
        self.assertEqual(cm.get("max_history"), 100)

    def test_set_and_get(self):
        from src.config_manager import ConfigManager
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            cm = ConfigManager(config_path=f.name)
        cm.set("test_key", "test_value")
        self.assertEqual(cm.get("test_key"), "test_value")

    def test_boolean_conversion(self):
        from src.config_manager import ConfigManager
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            cm = ConfigManager(config_path=f.name)
        cm.set("bool_true", "true")
        self.assertTrue(cm.get("bool_true"))
        cm.set("bool_false", "false")
        self.assertFalse(cm.get("bool_false"))


class TestTFIDFSearch(unittest.TestCase):
    """Test TF-IDF search engine."""

    def setUp(self):
        from src.knowledge_base import TFIDFSearch
        self.search = TFIDFSearch()

    def test_add_and_search(self):
        self.search.add_document("doc1", "Python programming language tutorial")
        self.search.add_document("doc2", "JavaScript web development guide")
        self.search.add_document("doc3", "Python machine learning with scikit-learn")

        results = self.search.search("Python programming")
        self.assertTrue(len(results) > 0)
        self.assertEqual(results[0]["id"], "doc1")

    def test_search_no_results(self):
        self.search.add_document("doc1", "Python programming")
        results = self.search.search("quantum physics")
        self.assertEqual(len(results), 0)

    def test_remove_document(self):
        self.search.add_document("doc1", "Python programming")
        self.search.remove_document("doc1")
        results = self.search.search("Python")
        self.assertEqual(len(results), 0)

    def test_cjk_support(self):
        self.search.add_document("doc1", "人工智能机器学习深度学习")
        self.search.add_document("doc2", "前端开发JavaScript框架")
        results = self.search.search("人工智能")
        self.assertTrue(len(results) > 0)
        self.assertEqual(results[0]["id"], "doc1")


class TestKnowledgeBase(unittest.TestCase):
    """Test knowledge base."""

    def setUp(self):
        from src.knowledge_base import KnowledgeBase
        self.db_file = tempfile.mktemp(suffix=".db")
        self.kb = KnowledgeBase(db_path=self.db_file)

    def tearDown(self):
        if os.path.exists(self.db_file):
            os.unlink(self.db_file)

    def test_add_note(self):
        note_id = self.kb.add_note("Test note content", title="Test Note")
        self.assertIsNotNone(note_id)
        note = self.kb.get_note(note_id)
        self.assertEqual(note["title"], "Test Note")
        self.assertEqual(note["content"], "Test note content")

    def test_auto_title(self):
        note_id = self.kb.add_note("This is a very long note content that should be truncated for the title")
        note = self.kb.get_note(note_id)
        self.assertTrue(len(note["title"]) <= 53)

    def test_update_note(self):
        note_id = self.kb.add_note("Original content")
        self.kb.update_note(note_id, content="Updated content")
        note = self.kb.get_note(note_id)
        self.assertEqual(note["content"], "Updated content")

    def test_delete_note(self):
        note_id = self.kb.add_note("To be deleted")
        self.kb.delete_note(note_id)
        self.assertIsNone(self.kb.get_note(note_id))

    def test_list_notes(self):
        self.kb.add_note("Note 1")
        self.kb.add_note("Note 2")
        notes = self.kb.list_notes()
        self.assertEqual(len(notes), 2)

    def test_search_notes(self):
        self.kb.add_note("Python programming tutorial", title="Python Guide")
        self.kb.add_note("JavaScript web development", title="JS Guide")
        results = self.kb.search("Python programming")
        self.assertTrue(len(results) > 0)

    def test_tags(self):
        self.kb.add_note("Content", tags=["python", "tutorial"])
        note = self.kb.list_notes()[0]
        self.assertIn("python", note["tags"])

    def test_stats(self):
        self.kb.add_note("Note 1", category="dev")
        self.kb.add_note("Note 2", category="dev")
        self.kb.add_note("Note 3", category="personal")
        stats = self.kb.get_stats()
        self.assertEqual(stats["total_notes"], 3)


class TestExporter(unittest.TestCase):
    """Test note exporter."""

    def setUp(self):
        from src.exporter import Exporter
        self.export_dir = tempfile.mkdtemp()
        self.exporter = Exporter(output_dir=self.export_dir)
        self.sample_notes = [
            {
                "id": "abc123",
                "title": "Test Note",
                "content": "This is test content.",
                "tags": ["test"],
                "category": "general",
                "created_at": "2025-01-01T00:00:00",
                "updated_at": "2025-01-01T00:00:00",
            }
        ]

    def tearDown(self):
        import shutil
        shutil.rmtree(self.export_dir, ignore_errors=True)

    def test_export_markdown(self):
        path = self.exporter.export(self.sample_notes, format="md")
        self.assertIsNotNone(path)
        self.assertTrue(os.path.exists(path))
        with open(path, "r") as f:
            content = f.read()
        self.assertIn("Test Note", content)

    def test_export_json(self):
        path = self.exporter.export(self.sample_notes, format="json")
        self.assertIsNotNone(path)
        with open(path, "r") as f:
            data = json.load(f)
        self.assertEqual(data["total_notes"], 1)

    def test_export_csv(self):
        path = self.exporter.export(self.sample_notes, format="csv")
        self.assertIsNotNone(path)
        with open(path, "r") as f:
            content = f.read()
        self.assertIn("Test Note", content)

    def test_export_empty(self):
        path = self.exporter.export([], format="md")
        self.assertIsNone(path)


class TestUtils(unittest.TestCase):
    """Test utility functions."""

    def test_format_file_size(self):
        from src.utils import format_file_size
        self.assertEqual(format_file_size(500), "500.0 B")
        self.assertEqual(format_file_size(1024), "1.0 KB")
        self.assertEqual(format_file_size(1048576), "1.0 MB")

    def test_format_duration(self):
        from src.utils import format_duration
        self.assertEqual(format_duration(0.5), "500ms")
        self.assertEqual(format_duration(30), "30.0s")
        self.assertEqual(format_duration(90), "1m 30s")

    def test_truncate_text(self):
        from src.utils import truncate_text
        self.assertEqual(truncate_text("Hello", 10), "Hello")
        self.assertEqual(truncate_text("Hello World", 8), "Hello...")

    def test_count_tokens_estimate(self):
        from src.utils import count_tokens_estimate
        count = count_tokens_estimate("Hello world, this is a test.")
        self.assertTrue(count > 0)

    def test_generate_id(self):
        from src.utils import generate_id
        id1 = generate_id("note_")
        id2 = generate_id("note_")
        self.assertTrue(id1.startswith("note_"))
        self.assertNotEqual(id1, id2)

    def test_compute_hash(self):
        from src.utils import compute_hash
        h1 = compute_hash("test")
        h2 = compute_hash("test")
        h3 = compute_hash("different")
        self.assertEqual(h1, h2)
        self.assertNotEqual(h1, h3)


class TestPluginSystem(unittest.TestCase):
    """Test plugin system."""

    def test_plugin_registration(self):
        from src.plugin_system import PluginManager, Plugin
        pm = PluginManager()

        class TestPlugin(Plugin):
            name = "test"
            description = "Test plugin"
            def execute(self):
                return "ok"

        pm.register(TestPlugin())
        self.assertIn("test", pm.plugins)
        info = pm.list_plugins()[0]
        self.assertEqual(info["name"], "test")

    def test_plugin_unregister(self):
        from src.plugin_system import PluginManager, Plugin
        pm = PluginManager()

        class TestPlugin(Plugin):
            name = "test"
            description = "Test"
            def execute(self):
                return "ok"

        pm.register(TestPlugin())
        pm.unregister("test")
        self.assertNotIn("test", pm.plugins)


if __name__ == "__main__":
    unittest.main(verbosity=2)
