#!/usr/bin/env python3
"""
NovaMind - Lightweight Terminal AI Personal Super Intelligence Engine
轻量级终端AI个人超级智能引擎

Usage:
    python -m src.novamind                    # Launch TUI Dashboard
    python -m src.novamind chat               # Start interactive chat
    python -m src.novamind ask "your question" # Quick ask
    python -m src.novamind note "content"     # Create a note
    python -m src.novamind search "keyword"   # Semantic search
    python -m src.novamind export --format md # Export notes
    python -m src.novamind config             # Configure settings
    python -m src.novamind version            # Show version
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src import __version__


def main():
    """Main entry point for NovaMind CLI."""
    args = sys.argv[1:]

    if not args or args[0] in ("--help", "-h", "help"):
        print(__doc__)
        return 0

    command = args[0].lower()

    if command in ("version", "-v", "--version"):
        print(f"NovaMind v{__version__}")
        return 0

    if command == "chat":
        from src.chat_engine import ChatEngine
        engine = ChatEngine()
        engine.run_interactive()
        return 0

    if command == "ask":
        if len(args) < 2:
            print("Error: Please provide a question. Usage: novamind ask \"your question\"")
            return 1
        from src.chat_engine import ChatEngine
        engine = ChatEngine()
        question = " ".join(args[1:])
        answer = engine.ask(question)
        print(f"\n🤖 NovaMind:\n{answer}\n")
        return 0

    if command == "note":
        if len(args) < 2:
            print("Error: Please provide note content. Usage: novamind note \"content\"")
            return 1
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        content = " ".join(args[1:])
        note_id = kb.add_note(content)
        print(f"✅ Note created successfully! ID: {note_id}")
        return 0

    if command == "notes":
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        notes = kb.list_notes(limit=20)
        if not notes:
            print("📭 No notes found.")
            return 0
        print(f"📋 Notes ({len(notes)} items):\n")
        for note in notes:
            print(f"  [{note['id']}] {note['title']}")
            print(f"      {note['content'][:80]}...")
            print(f"      🕐 {note['created_at']} | 🏷️ {', '.join(note.get('tags', []))}")
            print()
        return 0

    if command == "search":
        if len(args) < 2:
            print("Error: Please provide a search keyword. Usage: novamind search \"keyword\"")
            return 1
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        keyword = " ".join(args[1:])
        results = kb.search(keyword)
        if not results:
            print(f"🔍 No results found for: {keyword}")
            return 0
        print(f"🔍 Search results for \"{keyword}\" ({len(results)} items):\n")
        for r in results:
            print(f"  [{r['id']}] {r['title']} (score: {r['score']:.2f})")
            print(f"      {r['content'][:100]}...")
            print()
        return 0

    if command == "export":
        from src.knowledge_base import KnowledgeBase
        from src.exporter import Exporter
        kb = KnowledgeBase()
        notes = kb.list_notes(limit=1000)
        fmt = "md"
        for i, arg in enumerate(args):
            if arg in ("--format", "-f") and i + 1 < len(args):
                fmt = args[i + 1].lower()
        exporter = Exporter()
        output_path = exporter.export(notes, format=fmt)
        print(f"📤 Notes exported to: {output_path}")
        return 0

    if command == "config":
        from src.config_manager import ConfigManager
        cm = ConfigManager()
        if len(args) > 1:
            key, _, value = args[1].partition("=")
            if value:
                cm.set(key.strip(), value.strip())
                print(f"✅ Config updated: {key.strip()} = {value.strip()}")
            else:
                val = cm.get(key.strip())
                print(f"📋 {key.strip()} = {val}")
        else:
            cm.show_all()
        return 0

    if command == "tui":
        from src.tui_dashboard import TUIDashboard
        dashboard = TUIDashboard()
        dashboard.run()
        return 0

    print(f"Unknown command: {command}")
    print("Run 'novamind --help' for usage information.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
