# Contributing to NovaMind 🧠

Thank you for your interest in contributing to NovaMind! This guide will help you get started.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- A terminal/emulator

### Setup
```bash
git clone https://github.com/gitstq/NovaMind.git
cd NovaMind
python -m src.novamind --help
```

### Running Tests
```bash
python -m pytest tests/ -v
```

## 📋 Contribution Guidelines

### Code Style
- Follow PEP 8 conventions
- Use meaningful variable and function names
- Add docstrings to all public functions and classes
- Keep functions focused and under 50 lines when possible

### Commit Messages
Follow the [Angular Commit Convention](https://conventionalcommits.org/):
- `feat: add new feature`
- `fix: fix a bug`
- `docs: update documentation`
- `refactor: code refactoring`
- `test: add or update tests`
- `chore: maintenance tasks`

### Pull Request Process
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Reporting Issues
When reporting issues, please include:
- Operating system and Python version
- Steps to reproduce the issue
- Expected vs actual behavior
- Error messages or logs

## 🏗️ Architecture

```
NovaMind/
├── src/
│   ├── __init__.py          # Package info
│   ├── novamind.py          # CLI entry point
│   ├── chat_engine.py       # Multi-model AI chat engine
│   ├── knowledge_base.py    # Local knowledge storage & search
│   ├── config_manager.py    # Configuration management
│   ├── exporter.py          # Multi-format export
│   ├── tui_dashboard.py     # Interactive TUI dashboard
│   ├── plugin_system.py     # Plugin architecture
│   └── utils.py             # Utility functions
├── tests/
│   └── test_novamind.py     # Unit tests
├── setup.py                 # Package configuration
├── LICENSE                  # MIT License
└── README.md                # Documentation
```

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.
