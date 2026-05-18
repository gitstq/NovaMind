<p align="center">
  <h1 align="center">🧠 NovaMind</h1>
  <p align="center">
    <strong>Lightweight Terminal AI Personal Super Intelligence Engine</strong>
  </p>
  <p align="center">
    <a href="#-简体中文">简体中文</a> •
    <a href="#-繁體中文">繁體中文</a> •
    <a href="#-english">English</a>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
    <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
    <img src="https://img.shields.io/badge/Dependencies-Zero-success.svg" alt="Zero Dependencies">
    <img src="https://img.shields.io/badge/Platform-Cross%20Platform-orange.svg" alt="Cross Platform">
  </p>
</p>

---

# 🇨🇳 简体中文

## 🎉 项目介绍

**NovaMind** 是一款轻量级终端AI个人超级智能引擎，灵感来源于 GitHub Trending 热门项目 [openhuman](https://github.com/tinyhumansai/openhuman)。与原项目不同，NovaMind 采用 Python 实现，**零外部依赖**，纯标准库构建，专注于终端原生体验。

### 💡 核心价值
- 🔒 **隐私优先** — 所有数据完全本地化存储，不上传任何信息
- ⚡ **零依赖** — 纯 Python 标准库实现，无需安装任何第三方包
- 🤖 **多模型支持** — 支持 OpenAI、Anthropic Claude、DeepSeek、Ollama 本地模型
- 🧠 **智能知识库** — 内置 TF-IDF 语义搜索引擎，支持中英文
- 📊 **TUI 仪表盘** — 美观的终端交互界面

## ✨ 核心特性

- 🤖 **多模型 AI 对话** — OpenAI GPT / Anthropic Claude / DeepSeek / Ollama 本地模型一键切换
- 📝 **智能笔记管理** — 本地 SQLite 存储，支持标签、分类、全文搜索
- 🔍 **TF-IDF 语义搜索** — 零依赖实现，支持中英文混合搜索
- 📊 **交互式 TUI 仪表盘** — 彩色终端界面，菜单式操作
- 📤 **多格式导出** — 支持 Markdown / JSON / CSV 格式导出
- 🔌 **插件系统** — 可扩展的插件架构
- 🔐 **完全本地化** — 数据存储在 `~/.novamind/`，隐私无忧
- 🚀 **跨平台** — 支持 Windows / macOS / Linux

## 🚀 快速开始

### 环境要求
- Python 3.8 或更高版本
- 无需安装任何第三方依赖

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/NovaMind.git
cd NovaMind
```

### 使用

```bash
# 查看帮助
python -m src.novamind --help

# 启动 TUI 仪表盘
python -m src.novamind tui

# 开始 AI 对话
python -m src.novamind chat

# 快速提问
python -m src.novamind ask "什么是机器学习？"

# 创建笔记
python -m src.novamind note "这是一条测试笔记"

# 搜索笔记
python -m src.novamind search "关键词"

# 导出笔记
python -m src.novamind export --format md

# 配置 API Key
python -m src.novamind config openai_api_key=your_key_here
python -m src.novamind config default_model=openai
```

## 📖 详细使用指南

### 配置 AI 模型

```bash
# 配置 OpenAI
python -m src.novamind config openai_api_key=sk-xxx
python -m src.novamind config openai_model=gpt-4o-mini

# 配置 Anthropic Claude
python -m src.novamind config anthropic_api_key=sk-ant-xxx

# 配置 DeepSeek
python -m src.novamind config deepseek_api_key=sk-xxx

# 配置 Ollama（本地模型，无需 API Key）
python -m src.novamind config ollama_base_url=http://localhost:11434
python -m src.novamind config ollama_model=llama3

# 切换默认模型
python -m src.novamind config default_model=ollama
```

### 交互式对话

```bash
python -m src.novamind chat
```

在对话模式中支持以下命令：
- `model <name>` — 切换 AI 模型（openai/anthropic/deepseek/ollama）
- `history` — 查看对话历史
- `clear` — 清除对话历史
- `exit` — 退出

### 知识库管理

```bash
# 添加笔记
python -m src.novamind note "Python 是一种高级编程语言" --tags "python,编程"

# 列出所有笔记
python -m src.novamind notes

# 语义搜索
python -m src.novamind search "Python 编程"
```

## 💡 设计思路与迭代规划

### 设计理念
NovaMind 的设计遵循以下原则：
1. **零依赖哲学** — 不引入任何第三方库，确保最大兼容性
2. **隐私至上** — 所有数据本地存储，不依赖云服务
3. **终端原生** — 专为终端用户设计，TUI 优先
4. **可扩展性** — 插件架构支持功能扩展

### 后续规划
- [ ] 🔄 流式响应支持
- [ ] 📊 对话统计分析
- [ ] 🌐 Web UI 界面
- [ ] 📱 移动端适配
- [ ] 🔗 MCP 协议支持
- [ ] 🎨 更多主题

## 📦 打包与部署

### 作为 Python 包安装

```bash
pip install .
novamind --help
```

### 直接运行

```bash
python -m src.novamind
```

## 🤝 贡献指南

欢迎贡献代码！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

# 🇹🇼 繁體中文

## 🎉 專案介紹

**NovaMind** 是一款輕量級終端 AI 個人超級智慧引擎，靈感來自 GitHub Trending 熱門專案 [openhuman](https://github.com/tinyhumansai/openhuman)。與原專案不同，NovaMind 採用 Python 實現，**零外部依賴**，純標準庫構建，專注於終端原生體驗。

### 💡 核心價值
- 🔒 **隱私優先** — 所有資料完全本地化存儲，不上傳任何資訊
- ⚡ **零依賴** — 純 Python 標準庫實現，無需安裝任何第三方套件
- 🤖 **多模型支援** — 支援 OpenAI、Anthropic Claude、DeepSeek、Ollama 本地模型
- 🧠 **智慧知識庫** — 內建 TF-IDF 語意搜尋引擎，支援中英文
- 📊 **TUI 儀表板** — 美觀的終端互動介面

## ✨ 核心特性

- 🤖 **多模型 AI 對話** — OpenAI GPT / Anthropic Claude / DeepSeek / Ollama 本地模型一鍵切換
- 📝 **智慧筆記管理** — 本地 SQLite 存儲，支援標籤、分類、全文搜尋
- 🔍 **TF-IDF 語意搜尋** — 零依賴實現，支援中英文混合搜尋
- 📊 **互動式 TUI 儀表板** — 彩色終端介面，選單式操作
- 📤 **多格式匯出** — 支援 Markdown / JSON / CSV 格式匯出
- 🔌 **外掛系統** — 可擴展的外掛架構
- 🔐 **完全本地化** — 資料存儲在 `~/.novamind/`，隱私無憂
- 🚀 **跨平台** — 支援 Windows / macOS / Linux

## 🚀 快速開始

### 環境需求
- Python 3.8 或更高版本
- 無需安裝任何第三方依賴

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/NovaMind.git
cd NovaMind
```

### 使用

```bash
# 查看幫助
python -m src.novamind --help

# 啟動 TUI 儀表板
python -m src.novamind tui

# 開始 AI 對話
python -m src.novamind chat

# 快速提問
python -m src.novamind ask "什麼是機器學習？"

# 建立筆記
python -m src.novamind note "這是一條測試筆記"

# 搜尋筆記
python -m src.novamind search "關鍵詞"

# 匯出筆記
python -m src.novamind export --format md

# 設定 API Key
python -m src.novamind config openai_api_key=your_key_here
python -m src.novamind config default_model=openai
```

## 📖 詳細使用指南

### 設定 AI 模型

```bash
# 設定 OpenAI
python -m src.novamind config openai_api_key=sk-xxx
python -m src.novamind config openai_model=gpt-4o-mini

# 設定 Anthropic Claude
python -m src.novamind config anthropic_api_key=sk-ant-xxx

# 設定 DeepSeek
python -m src.novamind config deepseek_api_key=sk-xxx

# 設定 Ollama（本地模型，無需 API Key）
python -m src.novamind config ollama_base_url=http://localhost:11434
python -m src.novamind config ollama_model=llama3

# 切換預設模型
python -m src.novamind config default_model=ollama
```

## 💡 設計思路與迭代規劃

### 設計理念
1. **零依賴哲學** — 不引入任何第三方庫，確保最大相容性
2. **隱私至上** — 所有資料本地存儲，不依賴雲端服務
3. **終端原生** — 專為終端使用者設計，TUI 優先
4. **可擴展性** — 外掛架構支援功能擴展

### 後續規劃
- [ ] 🔄 串流回應支援
- [ ] 📊 對話統計分析
- [ ] 🌐 Web UI 介面
- [ ] 📱 行動端適配
- [ ] 🔗 MCP 協議支援

## 🤝 貢獻指南

歡迎貢獻程式碼！請閱讀 [CONTRIBUTING.md](CONTRIBUTING.md) 了解詳情。

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

# 🇬🇧 English

## 🎉 Introduction

**NovaMind** is a lightweight terminal AI personal super intelligence engine, inspired by the GitHub Trending project [openhuman](https://github.com/tinyhumansai/openhuman). Unlike the original project, NovaMind is built with Python, features **zero external dependencies**, uses only the standard library, and focuses on a native terminal experience.

### 💡 Core Value
- 🔒 **Privacy First** — All data stored locally, nothing uploaded to the cloud
- ⚡ **Zero Dependencies** — Pure Python standard library, no third-party packages needed
- 🤖 **Multi-Model Support** — OpenAI, Anthropic Claude, DeepSeek, Ollama local models
- 🧠 **Smart Knowledge Base** — Built-in TF-IDF semantic search engine with CJK support
- 📊 **TUI Dashboard** — Beautiful interactive terminal interface

## ✨ Key Features

- 🤖 **Multi-Model AI Chat** — Switch between OpenAI GPT / Anthropic Claude / DeepSeek / Ollama with one command
- 📝 **Smart Note Management** — Local SQLite storage with tags, categories, and full-text search
- 🔍 **TF-IDF Semantic Search** — Zero-dependency implementation supporting English and Chinese
- 📊 **Interactive TUI Dashboard** — Colorful terminal UI with menu-driven navigation
- 📤 **Multi-Format Export** — Export notes to Markdown / JSON / CSV
- 🔌 **Plugin System** — Extensible plugin architecture
- 🔐 **Fully Local** — Data stored in `~/.novamind/`, complete privacy
- 🚀 **Cross-Platform** — Windows / macOS / Linux

## 🚀 Quick Start

### Requirements
- Python 3.8 or higher
- No third-party dependencies required

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/NovaMind.git
cd NovaMind
```

### Usage

```bash
# Show help
python -m src.novamind --help

# Launch TUI Dashboard
python -m src.novamind tui

# Start AI Chat
python -m src.novamind chat

# Quick Ask
python -m src.novamind ask "What is machine learning?"

# Create a Note
python -m src.novamind note "This is a test note"

# Search Notes
python -m src.novamind search "keyword"

# Export Notes
python -m src.novamind export --format md

# Configure API Key
python -m src.novamind config openai_api_key=your_key_here
python -m src.novamind config default_model=openai
```

## 📖 Detailed Guide

### Configure AI Models

```bash
# Configure OpenAI
python -m src.novamind config openai_api_key=sk-xxx
python -m src.novamind config openai_model=gpt-4o-mini

# Configure Anthropic Claude
python -m src.novamind config anthropic_api_key=sk-ant-xxx

# Configure DeepSeek
python -m src.novamind config deepseek_api_key=sk-xxx

# Configure Ollama (local model, no API key needed)
python -m src.novamind config ollama_base_url=http://localhost:11434
python -m src.novamind config ollama_model=llama3

# Switch default model
python -m src.novamind config default_model=ollama
```

### Interactive Chat

```bash
python -m src.novamind chat
```

Available commands in chat mode:
- `model <name>` — Switch AI model (openai/anthropic/deepseek/ollama)
- `history` — View conversation history
- `clear` — Clear conversation history
- `exit` — Exit

### Knowledge Base Management

```bash
# Add a note
python -m src.novamind note "Python is a high-level programming language"

# List all notes
python -m src.novamind notes

# Semantic search
python -m src.novamind search "Python programming"
```

## 💡 Design Philosophy & Roadmap

### Design Principles
1. **Zero Dependency** — No third-party libraries for maximum compatibility
2. **Privacy First** — All data stored locally, no cloud dependency
3. **Terminal Native** — Designed for terminal users, TUI-first approach
4. **Extensibility** — Plugin architecture for feature expansion

### Roadmap
- [ ] 🔄 Streaming response support
- [ ] 📊 Conversation analytics
- [ ] 🌐 Web UI interface
- [ ] 📱 Mobile adaptation
- [ ] 🔗 MCP protocol support
- [ ] 🎨 More themes

## 📦 Packaging & Deployment

### Install as Python Package

```bash
pip install .
novamind --help
```

### Run Directly

```bash
python -m src.novamind
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">NovaMind Team</a>
</p>
