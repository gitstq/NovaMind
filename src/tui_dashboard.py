#!/usr/bin/env python3
"""
TUI Dashboard - Interactive terminal dashboard for NovaMind
TUI交互式仪表盘
"""

import os
import sys
import time
from datetime import datetime


class Colors:
    """Terminal color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"


class TUIDashboard:
    """Interactive TUI dashboard for NovaMind."""

    MENU_ITEMS = [
        ("💬", "Chat", "Start AI conversation"),
        ("📝", "Notes", "Manage knowledge notes"),
        ("🔍", "Search", "Semantic search notes"),
        ("📤", "Export", "Export notes to file"),
        ("⚙️", "Config", "Settings & configuration"),
        ("📊", "Stats", "Knowledge base statistics"),
        ("🚪", "Exit", "Quit NovaMind"),
    ]

    def __init__(self):
        """Initialize TUI dashboard."""
        self.running = True

    def _clear_screen(self):
        """Clear terminal screen."""
        os.system("cls" if os.name == "nt" else "clear")

    def _print_header(self):
        """Print dashboard header."""
        print(f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   🧠  N o v a M i n d                                    ║
║   Lightweight AI Personal Super Intelligence Engine       ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝{Colors.RESET}
{Colors.DIM}  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Colors.RESET}
""")

    def _print_menu(self):
        """Print main menu."""
        print(f"{Colors.BOLD}  ┌─ Main Menu ─────────────────────────────────────┐{Colors.RESET}")
        for i, (icon, name, desc) in enumerate(self.MENU_ITEMS, 1):
            print(f"  │  {Colors.CYAN}{i}{Colors.RESET}. {icon} {Colors.BOLD}{name:<8}{Colors.RESET} {Colors.DIM}{desc:<35} │")
        print(f"  └──────────────────────────────────────────────────┘")

    def _get_choice(self):
        """Get user menu choice."""
        try:
            choice = input(f"\n  {Colors.GREEN}→ Select option [1-{len(self.MENU_ITEMS)}]: {Colors.RESET}").strip()
            return int(choice) if choice.isdigit() else 0
        except (EOFError, KeyboardInterrupt):
            return len(self.MENU_ITEMS)

    def _chat_mode(self):
        """Enter chat mode."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  💬 Chat Mode{Colors.RESET}")
        print(f"  {Colors.DIM}Type 'back' to return to menu{Colors.RESET}\n")
        from src.chat_engine import ChatEngine
        engine = ChatEngine()
        while True:
            try:
                user_input = input(f"  {Colors.GREEN}🧑 You:{Colors.RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not user_input or user_input.lower() == "back":
                break
            try:
                answer = engine.ask(user_input)
                print(f"\n  {Colors.CYAN}🤖 NovaMind:{Colors.RESET}")
                # Word wrap for long responses
                for line in answer.split("\n"):
                    print(f"  {line}")
                print()
            except RuntimeError as e:
                print(f"  {Colors.RED}❌ {e}{Colors.RESET}\n")

    def _notes_mode(self):
        """Enter notes management mode."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  📝 Notes Management{Colors.RESET}")
        print(f"  {Colors.DIM}Commands: list, add, search, back{Colors.RESET}\n")
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        while True:
            try:
                cmd = input(f"  {Colors.GREEN}📝 Notes:{Colors.RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not cmd or cmd.lower() == "back":
                break
            parts = cmd.split(maxsplit=1)
            action = parts[0].lower()
            if action == "list":
                notes = kb.list_notes(limit=10)
                if not notes:
                    print(f"  {Colors.DIM}📭 No notes found.{Colors.RESET}\n")
                else:
                    for n in notes:
                        print(f"  [{n['id']}] {n['title']}")
                    print()
            elif action == "add" and len(parts) > 1:
                nid = kb.add_note(parts[1])
                print(f"  {Colors.GREEN}✅ Note created: {nid}{Colors.RESET}\n")
            elif action == "search" and len(parts) > 1:
                results = kb.search(parts[1])
                if not results:
                    print(f"  {Colors.DIM}🔍 No results.{Colors.RESET}\n")
                else:
                    for r in results:
                        print(f"  [{r['id']}] {r['title']} ({r['score']:.2f})")
                    print()
            else:
                print(f"  {Colors.DIM}Usage: list | add <content> | search <keyword> | back{Colors.RESET}\n")

    def _search_mode(self):
        """Enter search mode."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  🔍 Semantic Search{Colors.RESET}")
        print(f"  {Colors.DIM}Type 'back' to return to menu{Colors.RESET}\n")
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        while True:
            try:
                query = input(f"  {Colors.GREEN}🔍 Search:{Colors.RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not query or query.lower() == "back":
                break
            results = kb.search(query)
            if not results:
                print(f"  {Colors.DIM}No results found for: {query}{Colors.RESET}\n")
            else:
                print(f"  Found {len(results)} results:\n")
                for r in results:
                    print(f"  {Colors.CYAN}[{r['id']}]{Colors.RESET} {r['title']} (score: {r['score']:.2f})")
                    print(f"    {Colors.DIM}{r['content'][:100]}...{Colors.RESET}")
                print()

    def _export_mode(self):
        """Enter export mode."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  📤 Export Notes{Colors.RESET}\n")
        from src.knowledge_base import KnowledgeBase
        from src.exporter import Exporter
        kb = KnowledgeBase()
        notes = kb.list_notes(limit=1000)
        if not notes:
            print(f"  {Colors.DIM}📭 No notes to export.{Colors.RESET}\n")
            return
        exporter = Exporter()
        for fmt in ["md", "json", "csv"]:
            path = exporter.export(notes, format=fmt)
            if path:
                print(f"  {Colors.GREEN}✅ {fmt.upper()}: {path}{Colors.RESET}")
        print()

    def _config_mode(self):
        """Enter config mode."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  ⚙️ Configuration{Colors.RESET}")
        print(f"  {Colors.DIM}Type 'back' to return to menu{Colors.RESET}\n")
        from src.config_manager import ConfigManager
        cm = ConfigManager()
        while True:
            try:
                cmd = input(f"  {Colors.GREEN}⚙️ Config:{Colors.RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not cmd or cmd.lower() == "back":
                break
            if cmd.lower() == "show":
                cm.show_all()
            elif "=" in cmd:
                key, _, value = cmd.partition("=")
                cm.set(key.strip(), value.strip())
                print(f"  {Colors.GREEN}✅ Updated: {key.strip()}{Colors.RESET}\n")
            else:
                val = cm.get(cmd)
                print(f"  {cmd} = {val}\n")

    def _stats_mode(self):
        """Show statistics."""
        print(f"\n{Colors.CYAN}{Colors.BOLD}  📊 Knowledge Base Statistics{Colors.RESET}\n")
        from src.knowledge_base import KnowledgeBase
        kb = KnowledgeBase()
        stats = kb.get_stats()
        print(f"  {Colors.BOLD}Total Notes:{Colors.RESET} {stats['total_notes']}")
        if stats['categories']:
            print(f"\n  {Colors.BOLD}Categories:{Colors.RESET}")
            for cat, count in stats['categories'].items():
                bar = "█" * min(count, 20)
                print(f"    {cat:<15} {bar} {count}")
        if stats['top_tags']:
            print(f"\n  {Colors.BOLD}Top Tags:{Colors.RESET}")
            for tag, count in stats['top_tags']:
                print(f"    #{tag:<15} {count}")
        print()

    def run(self):
        """Run the TUI dashboard."""
        while self.running:
            self._clear_screen()
            self._print_header()
            self._print_menu()

            choice = self._get_choice()
            if choice == 1:
                self._chat_mode()
            elif choice == 2:
                self._notes_mode()
            elif choice == 3:
                self._search_mode()
            elif choice == 4:
                self._export_mode()
            elif choice == 5:
                self._config_mode()
            elif choice == 6:
                self._stats_mode()
            elif choice == 7:
                self.running = False
                self._clear_screen()
                print(f"\n  {Colors.CYAN}🧠 Thanks for using NovaMind! Goodbye!{Colors.RESET}\n")
            else:
                print(f"\n  {Colors.RED}Invalid option. Please try again.{Colors.RESET}")
                time.sleep(1)
