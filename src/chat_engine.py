#!/usr/bin/env python3
"""
Multi-Model AI Chat Engine - Supports OpenAI, Anthropic, DeepSeek, Ollama
多模型AI对话引擎 - 支持OpenAI、Anthropic、DeepSeek、Ollama
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime


class ModelProvider:
    """Base class for AI model providers."""

    name = "base"
    description = "Base model provider"

    def __init__(self, config):
        self.config = config

    def chat(self, messages, **kwargs):
        raise NotImplementedError

    def _make_request(self, url, headers, data, timeout=60):
        """Make HTTP request to API endpoint."""
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode("utf-8"),
            headers=headers,
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"API Error {e.code}: {body[:200]}")
        except urllib.error.URLError as e:
            raise RuntimeError(f"Connection Error: {e.reason}")


class OpenAIProvider(ModelProvider):
    """OpenAI API provider (also compatible with DeepSeek)."""

    name = "openai"
    description = "OpenAI GPT Models"

    def __init__(self, config):
        super().__init__(config)
        self.api_key = config.get("openai_api_key", "")
        self.base_url = config.get("openai_base_url", "https://api.openai.com/v1").rstrip("/")
        self.model = config.get("openai_model", "gpt-4o-mini")

    def chat(self, messages, **kwargs):
        if not self.api_key:
            raise RuntimeError("OpenAI API key not configured. Run: novamind config openai_api_key=YOUR_KEY")
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        data = {
            "model": kwargs.get("model", self.model),
            "messages": messages,
            "max_tokens": kwargs.get("max_tokens", 2048),
            "temperature": kwargs.get("temperature", 0.7),
        }
        result = self._make_request(url, headers, data)
        return result["choices"][0]["message"]["content"]


class AnthropicProvider(ModelProvider):
    """Anthropic Claude API provider."""

    name = "anthropic"
    description = "Anthropic Claude Models"

    def __init__(self, config):
        super().__init__(config)
        self.api_key = config.get("anthropic_api_key", "")
        self.model = config.get("anthropic_model", "claude-sonnet-4-20250514")

    def chat(self, messages, **kwargs):
        if not self.api_key:
            raise RuntimeError("Anthropic API key not configured. Run: novamind config anthropic_api_key=YOUR_KEY")
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "anthropic-dangerous-direct-browser-access": "true"
        }
        # Extract system message
        system_msg = ""
        chat_msgs = []
        for msg in messages:
            if msg["role"] == "system":
                system_msg = msg["content"]
            else:
                chat_msgs.append(msg)

        data = {
            "model": kwargs.get("model", self.model),
            "max_tokens": kwargs.get("max_tokens", 2048),
            "messages": chat_msgs,
        }
        if system_msg:
            data["system"] = system_msg
        result = self._make_request(url, headers, data)
        return result["content"][0]["text"]


class DeepSeekProvider(OpenAIProvider):
    """DeepSeek API provider (OpenAI-compatible)."""

    name = "deepseek"
    description = "DeepSeek Models"

    def __init__(self, config):
        super().__init__(config)
        self.name = "deepseek"
        self.api_key = config.get("deepseek_api_key", "")
        self.base_url = config.get("deepseek_base_url", "https://api.deepseek.com/v1").rstrip("/")
        self.model = config.get("deepseek_model", "deepseek-chat")


class OllamaProvider(ModelProvider):
    """Ollama local model provider."""

    name = "ollama"
    description = "Ollama Local Models"

    def __init__(self, config):
        super().__init__(config)
        self.base_url = config.get("ollama_base_url", "http://localhost:11434").rstrip("/")
        self.model = config.get("ollama_model", "llama3")

    def chat(self, messages, **kwargs):
        url = f"{self.base_url}/api/chat"
        headers = {"Content-Type": "application/json"}
        data = {
            "model": kwargs.get("model", self.model),
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": kwargs.get("temperature", 0.7),
                "num_predict": kwargs.get("max_tokens", 2048),
            }
        }
        result = self._make_request(url, headers, data)
        return result["message"]["content"]


class ChatEngine:
    """Main chat engine with multi-model support and conversation history."""

    SYSTEM_PROMPT = (
        "You are NovaMind, a helpful, knowledgeable, and privacy-focused AI assistant. "
        "You run entirely in the user's terminal, prioritizing their privacy and data security. "
        "Provide clear, concise, and accurate responses. When appropriate, use markdown formatting."
    )

    def __init__(self, config=None):
        """Initialize chat engine."""
        if config is None:
            from src.config_manager import ConfigManager
            config = ConfigManager().config
        self.config = config
        self.providers = {
            "openai": OpenAIProvider(config),
            "anthropic": AnthropicProvider(config),
            "deepseek": DeepSeekProvider(config),
            "ollama": OllamaProvider(config),
        }
        self.default_provider = config.get("default_model", "openai")
        self.history_file = os.path.join(
            os.path.expanduser("~/.novamind"),
            "chat_history.json"
        )
        self.conversation_history = []
        self._load_history()

    def _load_history(self):
        """Load conversation history from file."""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    self.conversation_history = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.conversation_history = []

    def _save_history(self):
        """Save conversation history to file."""
        max_history = self.config.get("max_history", 100)
        self.conversation_history = self.conversation_history[-max_history:]
        try:
            os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.conversation_history, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"⚠️ Failed to save history: {e}", file=sys.stderr)

    def ask(self, question, provider=None, **kwargs):
        """Send a question and get an answer."""
        provider_name = provider or self.default_provider
        if provider_name not in self.providers:
            raise ValueError(f"Unknown provider: {provider_name}. Available: {list(self.providers.keys())}")

        messages = [{"role": "system", "content": self.SYSTEM_PROMPT}]

        # Add recent conversation context (last 10 exchanges)
        context = self.conversation_history[-10:]
        for msg in context:
            messages.append(msg)

        messages.append({"role": "user", "content": question})

        provider = self.providers[provider_name]
        start_time = time.time()
        answer = provider.chat(messages, **kwargs)
        elapsed = time.time() - start_time

        # Save to history
        self.conversation_history.append({"role": "user", "content": question})
        self.conversation_history.append({"role": "assistant", "content": answer})
        if self.config.get("auto_save", True):
            self._save_history()

        # Print timing info
        print(f"  ⚡ [{provider_name}] {elapsed:.1f}s", file=sys.stderr)
        return answer

    def run_interactive(self):
        """Run interactive chat session."""
        print()
        print("=" * 60)
        print("  🧠 NovaMind - AI Personal Intelligence Engine")
        print("  Type 'exit' to quit, 'clear' to clear history")
        print("  Type 'model <name>' to switch provider (openai/anthropic/deepseek/ollama)")
        print("=" * 60)
        print()

        current_provider = self.default_provider
        print(f"  🤖 Current model: {current_provider}")
        print()

        while True:
            try:
                user_input = input("  🧑 You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n\n👋 Goodbye!")
                break

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit", "q"):
                print("\n👋 Goodbye!")
                break

            if user_input.lower() == "clear":
                self.conversation_history = []
                self._save_history()
                print("  🗑️ History cleared.\n")
                continue

            if user_input.lower().startswith("model "):
                model_name = user_input[6:].strip().lower()
                if model_name in self.providers:
                    current_provider = model_name
                    print(f"  ✅ Switched to: {model_name}\n")
                else:
                    print(f"  ❌ Unknown model. Available: {', '.join(self.providers.keys())}\n")
                continue

            if user_input.lower() == "history":
                if not self.conversation_history:
                    print("  📭 No conversation history.\n")
                else:
                    print(f"  📜 History ({len(self.conversation_history)} messages):\n")
                    for msg in self.conversation_history[-10:]:
                        role = "🧑" if msg["role"] == "user" else "🤖"
                        content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
                        print(f"    {role} {content}")
                    print()
                continue

            try:
                answer = self.ask(user_input, provider=current_provider)
                print(f"\n  🤖 NovaMind:\n  {answer}\n")
            except RuntimeError as e:
                print(f"\n  ❌ Error: {e}\n")
            except Exception as e:
                print(f"\n  ❌ Unexpected error: {e}\n")
