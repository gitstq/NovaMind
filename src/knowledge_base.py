#!/usr/bin/env python3
"""
Knowledge Base - Local note storage with semantic search
知识库 - 本地笔记存储与语义搜索
"""

import json
import math
import os
import re
import sqlite3
import sys
import uuid
from collections import Counter
from datetime import datetime


class TFIDFSearch:
    """TF-IDF based semantic search engine (zero dependencies)."""

    STOP_WORDS = {
        "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "could",
        "should", "may", "might", "shall", "can", "need", "dare", "ought",
        "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
        "as", "into", "through", "during", "before", "after", "above", "below",
        "between", "out", "off", "over", "under", "again", "further", "then",
        "once", "here", "there", "when", "where", "why", "how", "all", "both",
        "each", "few", "more", "most", "other", "some", "such", "no", "nor",
        "not", "only", "own", "same", "so", "than", "too", "very", "just",
        "because", "but", "and", "or", "if", "while", "about", "up", "it",
        "its", "this", "that", "these", "those", "i", "me", "my", "we",
        "our", "you", "your", "he", "him", "his", "she", "her", "they",
        "them", "their", "what", "which", "who", "whom", "whose",
        "的", "了", "在", "是", "我", "有", "和", "就", "不", "人", "都",
        "一", "一个", "上", "也", "很", "到", "说", "要", "去", "你",
        "会", "着", "没有", "看", "好", "自己", "这",
    }

    def __init__(self):
        """Initialize TF-IDF search engine."""
        self.documents = {}
        self.idf = {}
        self.doc_count = 0

    def _tokenize(self, text):
        """Tokenize text into words."""
        # Extract words (including CJK characters)
        words = re.findall(r'[\u4e00-\u9fff]|[a-zA-Z0-9]+', text.lower())
        return [w for w in words if w not in self.STOP_WORDS and (len(w) > 1 or '\u4e00' <= w <= '\u9fff')]

    def add_document(self, doc_id, text):
        """Add a document to the index."""
        tokens = self._tokenize(text)
        self.documents[doc_id] = tokens
        self.doc_count += 1
        self._update_idf()

    def remove_document(self, doc_id):
        """Remove a document from the index."""
        if doc_id in self.documents:
            del self.documents[doc_id]
            self.doc_count = len(self.documents)
            self._update_idf()

    def _update_idf(self):
        """Update IDF values for all terms."""
        doc_freq = Counter()
        for tokens in self.documents.values():
            unique_tokens = set(tokens)
            for token in unique_tokens:
                doc_freq[token] += 1
        self.idf = {}
        for term, freq in doc_freq.items():
            self.idf[term] = math.log((self.doc_count + 1) / (freq + 1)) + 1

    def search(self, query, top_k=10):
        """Search for documents matching the query."""
        query_tokens = self._tokenize(query)
        if not query_tokens:
            return []

        scores = {}
        for doc_id, doc_tokens in self.documents.items():
            score = 0.0
            doc_token_count = Counter(doc_tokens)
            doc_len = len(doc_tokens) if doc_tokens else 1

            for token in query_tokens:
                if token in doc_token_count:
                    tf = doc_token_count[token] / doc_len
                    idf = self.idf.get(token, 1.0)
                    score += tf * idf

            if score > 0:
                scores[doc_id] = score

        # Normalize scores
        max_score = max(scores.values()) if scores else 1.0
        results = []
        for doc_id, score in sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]:
            results.append({
                "id": doc_id,
                "score": score / max_score,
            })
        return results


class KnowledgeBase:
    """Local knowledge base with SQLite storage and semantic search."""

    def __init__(self, db_path=None):
        """Initialize knowledge base."""
        if db_path is None:
            data_dir = os.path.expanduser("~/.novamind")
            os.makedirs(data_dir, exist_ok=True)
            db_path = os.path.join(data_dir, "knowledge.db")
        self.db_path = db_path
        self.search_engine = TFIDFSearch()
        self._init_db()
        self._rebuild_search_index()

    def _init_db(self):
        """Initialize SQLite database."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    tags TEXT DEFAULT '[]',
                    category TEXT DEFAULT 'general',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    messages TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def _rebuild_search_index(self):
        """Rebuild TF-IDF search index from database."""
        notes = self._get_all_notes_raw()
        for note in notes:
            text = f"{note['title']} {note['content']}"
            self.search_engine.add_document(note['id'], text)

    def _get_all_notes_raw(self):
        """Get all notes from database."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT * FROM notes ORDER BY created_at DESC").fetchall()
            return [dict(row) for row in rows]

    def add_note(self, content, title=None, tags=None, category="general"):
        """Add a new note to the knowledge base."""
        note_id = str(uuid.uuid4())[:8]
        now = datetime.now().isoformat()

        if title is None:
            # Auto-generate title from content
            title = content[:50].replace("\n", " ").strip()
            if len(content) > 50:
                title += "..."

        if tags is None:
            tags = []
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.split(",") if t.strip()]

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO notes (id, title, content, tags, category, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (note_id, title, content, json.dumps(tags, ensure_ascii=False), category, now, now)
            )
            conn.commit()

        # Update search index
        text = f"{title} {content}"
        self.search_engine.add_document(note_id, text)

        return note_id

    def get_note(self, note_id):
        """Get a specific note by ID."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
            if row:
                note = dict(row)
                note["tags"] = json.loads(note.get("tags", "[]"))
                return note
        return None

    def update_note(self, note_id, content=None, title=None, tags=None):
        """Update an existing note."""
        note = self.get_note(note_id)
        if not note:
            return False

        now = datetime.now().isoformat()
        new_title = title if title is not None else note["title"]
        new_content = content if content is not None else note["content"]
        new_tags = tags if tags is not None else note["tags"]

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "UPDATE notes SET title=?, content=?, tags=?, updated_at=? WHERE id=?",
                (new_title, new_content, json.dumps(new_tags, ensure_ascii=False), now, note_id)
            )
            conn.commit()

        # Rebuild search index for this document
        self.search_engine.remove_document(note_id)
        self.search_engine.add_document(note_id, f"{new_title} {new_content}")
        return True

    def delete_note(self, note_id):
        """Delete a note."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            conn.commit()
        self.search_engine.remove_document(note_id)
        return True

    def list_notes(self, limit=50, offset=0, category=None):
        """List notes with pagination."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            if category:
                rows = conn.execute(
                    "SELECT * FROM notes WHERE category=? ORDER BY created_at DESC LIMIT ? OFFSET ?",
                    (category, limit, offset)
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM notes ORDER BY created_at DESC LIMIT ? OFFSET ?",
                    (limit, offset)
                ).fetchall()
            notes = []
            for row in rows:
                note = dict(row)
                note["tags"] = json.loads(note.get("tags", "[]"))
                notes.append(note)
            return notes

    def search(self, query, top_k=10, min_score=0.1):
        """Search notes using TF-IDF semantic search."""
        results = self.search_engine.search(query, top_k=top_k * 2)
        min_score = float(min_score)

        notes = []
        for r in results:
            if r["score"] < min_score:
                continue
            note = self.get_note(r["id"])
            if note:
                note["score"] = r["score"]
                notes.append(note)
            if len(notes) >= top_k:
                break
        return notes

    def get_stats(self):
        """Get knowledge base statistics."""
        with sqlite3.connect(self.db_path) as conn:
            total_notes = conn.execute("SELECT COUNT(*) FROM notes").fetchone()[0]
            categories = conn.execute(
                "SELECT category, COUNT(*) as count FROM notes GROUP BY category"
            ).fetchall()
            all_tags = conn.execute("SELECT tags FROM notes").fetchall()
            tag_counter = Counter()
            for row in all_tags:
                tags = json.loads(row[0]) if row[0] else []
                tag_counter.update(tags)

        return {
            "total_notes": total_notes,
            "categories": dict(categories),
            "top_tags": tag_counter.most_common(10),
        }
