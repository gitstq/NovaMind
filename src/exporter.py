#!/usr/bin/env python3
"""
Exporter - Multi-format note export (Markdown, JSON, CSV)
导出器 - 多格式笔记导出
"""

import csv
import io
import json
import os
import sys
from datetime import datetime


class Exporter:
    """Multi-format note exporter."""

    def __init__(self, output_dir=None):
        """Initialize exporter."""
        if output_dir is None:
            output_dir = os.path.join(os.getcwd(), "exports")
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def export(self, notes, format="md", filename=None):
        """Export notes to specified format."""
        if not notes:
            print("⚠️ No notes to export.", file=sys.stderr)
            return None

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        if format in ("markdown", "md"):
            return self._export_markdown(notes, filename or f"novamind_notes_{timestamp}.md")
        elif format in ("json",):
            return self._export_json(notes, filename or f"novamind_notes_{timestamp}.json")
        elif format in ("csv",):
            return self._export_csv(notes, filename or f"novamind_notes_{timestamp}.csv")
        else:
            print(f"⚠️ Unsupported format: {format}. Supported: md, json, csv", file=sys.stderr)
            return None

    def _export_markdown(self, notes, filename):
        """Export notes to Markdown format."""
        filepath = os.path.join(self.output_dir, filename)
        lines = []
        lines.append("# 🧠 NovaMind Knowledge Base Export")
        lines.append(f"\n> Exported at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"> Total notes: {len(notes)}")
        lines.append("\n---\n")

        for i, note in enumerate(notes, 1):
            title = note.get("title", "Untitled")
            content = note.get("content", "")
            tags = note.get("tags", [])
            category = note.get("category", "general")
            created = note.get("created_at", "Unknown")
            updated = note.get("updated_at", "Unknown")

            lines.append(f"## {i}. {title}")
            lines.append(f"\n- **ID**: `{note.get('id', 'N/A')}`")
            lines.append(f"- **Category**: {category}")
            if tags:
                lines.append(f"- **Tags**: {', '.join(f'`{t}`' for t in tags)}")
            lines.append(f"- **Created**: {created}")
            lines.append(f"- **Updated**: {updated}")
            lines.append(f"\n{content}")
            lines.append("\n---\n")

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        return filepath

    def _export_json(self, notes, filename):
        """Export notes to JSON format."""
        filepath = os.path.join(self.output_dir, filename)
        export_data = {
            "exported_at": datetime.now().isoformat(),
            "total_notes": len(notes),
            "source": "NovaMind",
            "version": "1.0.0",
            "notes": notes,
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        return filepath

    def _export_csv(self, notes, filename):
        """Export notes to CSV format."""
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Title", "Content", "Tags", "Category", "Created", "Updated"])
            for note in notes:
                writer.writerow([
                    note.get("id", ""),
                    note.get("title", ""),
                    note.get("content", ""),
                    ",".join(note.get("tags", [])),
                    note.get("category", ""),
                    note.get("created_at", ""),
                    note.get("updated_at", ""),
                ])
        return filepath
