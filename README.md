<div align="center">

# 🕵️ CloakPilot-CLI

**终端隐形浏览器智能操控引擎**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Playwright](https://img.shields.io/badge/Playwright-1.40%2B-orange?logo=playwright)](https://playwright.dev)
[![Code style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

**CloakPilot-CLI** 是一款专为 **AI Agent** 和开发者打造的**终端隐形浏览器智能操控引擎**。在 AI 自动化时代，传统的浏览器自动化工具频繁被 Cloudflare、reCAPTCHA 等反爬机制拦截，严重影响 AI Agent 的网页操作能力。

本项目参考了 [CloakBrowser](https://github.com/CloakHQ/CloakBrowser) 的产品逻辑，但进行了**100%独立自研开发**，并做了大量差异化优化：

- 🖥️ **终端交互界面 (TUI)** - 无需编写代码，通过可视化终端界面操控浏览器
- 🤖 **MCP 原生支持** - 与 Claude Code、Cursor 等 AI 编码代理无缝集成
- 🇨🇳 **中文互联网专项适配** - 针对国内特有反爬机制优化
- ⚖️ **合规白名单机制** - 内置使用场景限制，防止滥用
- 🔌 **插件化架构** - 支持自定义指纹策略扩展

### ✨ 核心特性

| 特性 | 说明 |
|:---:|:---|
| 🥷 **多重指纹掩码** | WebGL、Canvas、字体、时区、语言等多维度指纹伪装 |
| 🎭 **智能指纹生成** | 基于真实设备数据生成高可信度浏览器指纹 |
| 🌐 **Playwright 兼容** | 完全兼容 Playwright API，零迁移成本 |
| 🖥️ **终端交互界面** | 基于 Textual 的精美 TUI，可视化操控 |
| 🤖 **MCP 服务** | 提供 Model Context Protocol 服务，AI 代理直接调用 |
| 🔌 **插件系统** | 钩子式插件架构，支持自定义扩展 |
| ⚖️ **合规模式** | 内置频率限制、robots.txt 遵守、使用白名单 |
| 📸 **截图/PDF 导出** | 一键截取网页截图或导出 PDF |
| 🧪 **反检测测试** | 集成多个检测站点，实时验证隐形效果 |

### 🚀 快速开始

#### 环境要求

- **Python** 3.10 或更高版本
- **操作系统** Windows / macOS / Linux

#### 安装步骤

```bash
# 方式1: 使用 pip 安装
pip install cloakpilot-cli

# 方式2: 从源码安装
git clone https://github.com/gitstq/CloakPilot-CLI.git
cd CloakPilot-CLI
pip install -e ".[dev]"

# 安装 Playwright 浏览器
playwright install chromium
```

#### 初始化工作目录

```bash
cloakpilot init
```

#### 快速访问网页

```bash
# 快速启动隐形浏览器访问指定URL
cloakpilot quick https://example.com

# 保存截图
cloakpilot quick https://example.com --screenshot

# 使用有头模式（可见浏览器窗口）
cloakpilot quick https://example.com --no-headless
```

#### 启动交互式界面

```bash
cloakpilot tui
```

### 📖 详细使用指南

#### 🎭 指纹管理

```bash
# 生成新指纹
cloakpilot stealth generate --name "my-profile" --platform win

# 列出所有指纹
cloakpilot stealth list

# 查看指纹详情
cloakpilot stealth show <指纹ID>

# 删除指纹
cloakpilot stealth delete <指纹ID> --force
```

#### 🌐 浏览器操控

```bash
# 启动浏览器并访问URL
cloakpilot browser launch --url https://example.com

# 使用指定指纹
cloakpilot browser launch --url https://example.com --profile <指纹ID>

# 使用代理
cloakpilot browser launch --url https://example.com --proxy http://127.0.0.1:7890

# 截取网页截图
cloakpilot browser screenshot https://example.com --output screenshot.png

# 导出PDF
cloakpilot browser pdf https://example.com --output page.pdf
```

#### 🧪 反检测测试

```bash
# 运行综合检测测试
cloakpilot test detection

# 使用指定指纹测试
cloakpilot test detection --profile <指纹ID>

# 测试指纹唯一性
cloakpilot test fingerprint

# 查看可用测试站点
cloakpilot test sites
```

#### 🤖 MCP 服务

```bash
# 启动 MCP 服务
cloakpilot mcp start --port 8765

# 查看 MCP 配置
cloakpilot mcp config
```

将以下配置添加到您的 MCP 客户端：

```json
{
  "mcpServers": {
    "cloakpilot": {
      "command": "cloakpilot",
      "args": ["mcp", "start"]
    }
  }
}
```

### 💡 设计思路与迭代规划

#### 技术选型原因

| 技术 | 选型理由 |
|:---|:---|
| **Playwright** | 微软官方维护，API 现代化，支持所有主流浏览器 |
| **Textual** | Python 生态中最成熟的 TUI 框架，支持 CSS 样式 |
| **Typer** | 基于 Click，类型注解友好，自动生成帮助文档 |
| **Pydantic** | 数据校验行业标准，支持 Settings 管理 |
| **MCP** | Anthropic 推出的开放协议，AI 工具集成标准 |

#### 后续迭代计划

- [ ] **v1.1.0** - 指纹池自动轮换、Cookie 持久化、会话恢复
- [ ] **v1.2.0** - 国内验证码识别集成（滑块、点选、旋转）
- [ ] **v1.3.0** - 分布式浏览器集群、代理池集成
- [ ] **v2.0.0** - 可视化指纹编辑器、AI 智能指纹优化

### 📦 打包与部署

#### 本地开发

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest tests/ -v

# 代码格式化
black src tests
isort src tests

# 代码检查
ruff check src tests
mypy src
```

#### 构建分发包

```bash
python -m build
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

- 🐛 **Bug 报告**: 请使用 `bug` 标签提交 Issue
- ✨ **功能建议**: 请使用 `feature` 标签提交 Issue
- 🔧 **代码贡献**: 请遵循 PEP 8 规范，提交前运行测试

### 📄 开源协议

本项目采用 [MIT 协议](LICENSE) 开源。

---

## 繁體中文

### 🎉 專案介紹

**CloakPilot-CLI** 是一款專為 **AI Agent** 和開發者打造的**終端隱形瀏覽器智能操控引擎**。在 AI 自動化時代，傳統的瀏覽器自動化工具頻繁被 Cloudflare、reCAPTCHA 等反爬機制攔截，嚴重影響 AI Agent 的網頁操作能力。

本專案參考了 [CloakBrowser](https://github.com/CloakHQ/CloakBrowser) 的產品邏輯，但進行了**100%獨立自研開發**，並做了大量差異化優化：

- 🖥️ **終端交互介面 (TUI)** - 無需編寫代碼，通過可視化終端介面操控瀏覽器
- 🤖 **MCP 原生支援** - 與 Claude Code、Cursor 等 AI 編碼代理無縫整合
- 🇨🇳 **中文網際網路專項適配** - 針對國內特有反爬機制優化
- ⚖️ **合規白名單機制** - 內建使用場景限制，防止濫用
- 🔌 **外掛化架構** - 支援自定義指紋策略擴展

### ✨ 核心特性

| 特性 | 說明 |
|:---:|:---|
| 🥷 **多重指紋掩碼** | WebGL、Canvas、字體、時區、語言等多維度指紋偽裝 |
| 🎭 **智能指紋生成** | 基於真實裝置資料生成高可信度瀏覽器指紋 |
| 🌐 **Playwright 相容** | 完全相容 Playwright API，零遷移成本 |
| 🖥️ **終端交互介面** | 基於 Textual 的精美 TUI，可視化操控 |
| 🤖 **MCP 服務** | 提供 Model Context Protocol 服務，AI 代理直接呼叫 |
| 🔌 **外掛系統** | 鉤子式外掛架構，支援自定義擴展 |
| ⚖️ **合規模式** | 內建頻率限制、robots.txt 遵守、使用白名單 |
| 📸 **截圖/PDF 匯出** | 一鍵截取網頁截圖或匯出 PDF |
| 🧪 **反檢測測試** | 整合多個檢測站點，實時驗證隱形效果 |

### 🚀 快速開始

#### 環境要求

- **Python** 3.10 或更高版本
- **作業系統** Windows / macOS / Linux

#### 安裝步驟

```bash
# 方式1: 使用 pip 安裝
pip install cloakpilot-cli

# 方式2: 從原始碼安裝
git clone https://github.com/gitstq/CloakPilot-CLI.git
cd CloakPilot-CLI
pip install -e ".[dev]"

# 安裝 Playwright 瀏覽器
playwright install chromium
```

#### 初始化工作目錄

```bash
cloakpilot init
```

#### 快速訪問網頁

```bash
# 快速啟動隱形瀏覽器訪問指定URL
cloakpilot quick https://example.com

# 儲存截圖
cloakpilot quick https://example.com --screenshot

# 使用有頭模式（可見瀏覽器視窗）
cloakpilot quick https://example.com --no-headless
```

#### 啟動交互式介面

```bash
cloakpilot tui
```

### 📖 詳細使用指南

#### 🎭 指紋管理

```bash
# 生成新指紋
cloakpilot stealth generate --name "my-profile" --platform win

# 列出所有指紋
cloakpilot stealth list

# 檢視指紋詳情
cloakpilot stealth show <指紋ID>

# 刪除指紋
cloakpilot stealth delete <指紋ID> --force
```

#### 🌐 瀏覽器操控

```bash
# 啟動瀏覽器並訪問URL
cloakpilot browser launch --url https://example.com

# 使用指定指紋
cloakpilot browser launch --url https://example.com --profile <指紋ID>

# 使用代理
cloakpilot browser launch --url https://example.com --proxy http://127.0.0.1:7890

# 截取網頁截圖
cloakpilot browser screenshot https://example.com --output screenshot.png

# 匯出PDF
cloakpilot browser pdf https://example.com --output page.pdf
```

#### 🧪 反檢測測試

```bash
# 執行綜合檢測測試
cloakpilot test detection

# 使用指定指紋測試
cloakpilot test detection --profile <指紋ID>

# 測試指紋唯一性
cloakpilot test fingerprint

# 檢視可用測試站點
cloakpilot test sites
```

#### 🤖 MCP 服務

```bash
# 啟動 MCP 服務
cloakpilot mcp start --port 8765

# 檢視 MCP 配置
cloakpilot mcp config
```

將以下配置新增到您的 MCP 客戶端：

```json
{
  "mcpServers": {
    "cloakpilot": {
      "command": "cloakpilot",
      "args": ["mcp", "start"]
    }
  }
}
```

### 💡 設計思路與迭代規劃

#### 技術選型原因

| 技術 | 選型理由 |
|:---|:---|
| **Playwright** | 微軟官方維護，API 現代化，支援所有主流瀏覽器 |
| **Textual** | Python 生態中最成熟的 TUI 框架，支援 CSS 樣式 |
| **Typer** | 基於 Click，型別註解友好，自動生成說明文件 |
| **Pydantic** | 資料校驗行業標準，支援 Settings 管理 |
| **MCP** | Anthropic 推出的開放協議，AI 工具整合標準 |

#### 後續迭代計劃

- [ ] **v1.1.0** - 指紋池自動輪換、Cookie 持久化、會話恢復
- [ ] **v1.2.0** - 國內驗證碼識別整合（滑塊、點選、旋轉）
- [ ] **v1.3.0** - 分散式瀏覽器叢集、代理池整合
- [ ] **v2.0.0** - 可視化指紋編輯器、AI 智能指紋優化

### 📦 打包與部署

#### 本地開發

```bash
# 安裝開發依賴
pip install -e ".[dev]"

# 執行測試
pytest tests/ -v

# 程式碼格式化
black src tests
isort src tests

# 程式碼檢查
ruff check src tests
mypy src
```

#### 建置分發包

```bash
python -m build
```

### 🤝 貢獻指南

歡迎提交 Issue 和 Pull Request！

- 🐛 **Bug 報告**: 請使用 `bug` 標籤提交 Issue
- ✨ **功能建議**: 請使用 `feature` 標籤提交 Issue
- 🔧 **程式碼貢獻**: 請遵循 PEP 8 規範，提交前執行測試

### 📄 開源協議

本專案採用 [MIT 協議](LICENSE) 開源。

---

## English

### 🎉 Introduction

**CloakPilot-CLI** is a **terminal stealth browser intelligent control engine** designed for **AI Agents** and developers. In the era of AI automation, traditional browser automation tools are frequently blocked by anti-bot mechanisms like Cloudflare and reCAPTCHA, severely impacting AI Agent's web operation capabilities.

This project references the product logic of [CloakBrowser](https://github.com/CloakHQ/CloakBrowser) but has undergone **100% independent R&D development** with extensive differentiated optimizations:

- 🖥️ **Terminal User Interface (TUI)** - Control browsers through a visual terminal interface without writing code
- 🤖 **Native MCP Support** - Seamless integration with Claude Code, Cursor, and other AI coding agents
- 🇨🇳 **Chinese Internet Specialization** - Optimized for domestic anti-bot mechanisms
- ⚖️ **Compliance Whitelist** - Built-in usage scenario restrictions to prevent abuse
- 🔌 **Plugin Architecture** - Supports custom fingerprint strategy extensions

### ✨ Core Features

| Feature | Description |
|:---:|:---|
| 🥷 **Multi-layer Fingerprint Masking** | WebGL, Canvas, Font, Timezone, Language and other multi-dimensional fingerprint camouflage |
| 🎭 **Intelligent Fingerprint Generation** | Generate high-credibility browser fingerprints based on real device data |
| 🌐 **Playwright Compatible** | Fully compatible with Playwright API, zero migration cost |
| 🖥️ **Terminal Interactive Interface** | Beautiful TUI based on Textual, visual control |
| 🤖 **MCP Service** | Provides Model Context Protocol service for direct AI agent invocation |
| 🔌 **Plugin System** | Hook-based plugin architecture supporting custom extensions |
| ⚖️ **Compliance Mode** | Built-in rate limiting, robots.txt compliance, usage whitelist |
| 📸 **Screenshot/PDF Export** | One-click webpage screenshot or PDF export |
| 🧪 **Anti-detection Testing** | Integrated multiple detection sites for real-time stealth verification |

### 🚀 Quick Start

#### Requirements

- **Python** 3.10 or higher
- **OS** Windows / macOS / Linux

#### Installation

```bash
# Method 1: Install via pip
pip install cloakpilot-cli

# Method 2: Install from source
git clone https://github.com/gitstq/CloakPilot-CLI.git
cd CloakPilot-CLI
pip install -e ".[dev]"

# Install Playwright browser
playwright install chromium
```

#### Initialize Workspace

```bash
cloakpilot init
```

#### Quick Access

```bash
# Quickly launch stealth browser to visit URL
cloakpilot quick https://example.com

# Save screenshot
cloakpilot quick https://example.com --screenshot

# Use headed mode (visible browser window)
cloakpilot quick https://example.com --no-headless
```

#### Launch Interactive Interface

```bash
cloakpilot tui
```

### 📖 Detailed Usage Guide

#### 🎭 Fingerprint Management

```bash
# Generate new fingerprint
cloakpilot stealth generate --name "my-profile" --platform win

# List all fingerprints
cloakpilot stealth list

# Show fingerprint details
cloakpilot stealth show <fingerprint-id>

# Delete fingerprint
cloakpilot stealth delete <fingerprint-id> --force
```

#### 🌐 Browser Control

```bash
# Launch browser and visit URL
cloakpilot browser launch --url https://example.com

# Use specific fingerprint
cloakpilot browser launch --url https://example.com --profile <fingerprint-id>

# Use proxy
cloakpilot browser launch --url https://example.com --proxy http://127.0.0.1:7890

# Take webpage screenshot
cloakpilot browser screenshot https://example.com --output screenshot.png

# Export PDF
cloakpilot browser pdf https://example.com --output page.pdf
```

#### 🧪 Anti-detection Testing

```bash
# Run comprehensive detection test
cloakpilot test detection

# Test with specific fingerprint
cloakpilot test detection --profile <fingerprint-id>

# Test fingerprint uniqueness
cloakpilot test fingerprint

# View available test sites
cloakpilot test sites
```

#### 🤖 MCP Service

```bash
# Start MCP service
cloakpilot mcp start --port 8765

# View MCP configuration
cloakpilot mcp config
```

Add the following configuration to your MCP client:

```json
{
  "mcpServers": {
    "cloakpilot": {
      "command": "cloakpilot",
      "args": ["mcp", "start"]
    }
  }
}
```

### 💡 Design Philosophy & Roadmap

#### Technology Choices

| Technology | Rationale |
|:---|:---|
| **Playwright** | Officially maintained by Microsoft, modern API, supports all major browsers |
| **Textual** | Most mature TUI framework in Python ecosystem, supports CSS styling |
| **Typer** | Based on Click, type annotation friendly, auto-generates help docs |
| **Pydantic** | Industry standard for data validation, supports Settings management |
| **MCP** | Open protocol by Anthropic, standard for AI tool integration |

#### Roadmap

- [ ] **v1.1.0** - Fingerprint pool auto-rotation, Cookie persistence, Session recovery
- [ ] **v1.2.0** - Domestic CAPTCHA recognition integration (slider, click, rotate)
- [ ] **v1.3.0** - Distributed browser cluster, Proxy pool integration
- [ ] **v2.0.0** - Visual fingerprint editor, AI intelligent fingerprint optimization

### 📦 Packaging & Deployment

#### Local Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Code formatting
black src tests
isort src tests

# Code linting
ruff check src tests
mypy src
```

#### Build Distribution Package

```bash
python -m build
```

### 🤝 Contributing

Issues and Pull Requests are welcome!

- 🐛 **Bug Reports**: Please submit Issues with `bug` label
- ✨ **Feature Requests**: Please submit Issues with `feature` label
- 🔧 **Code Contributions**: Please follow PEP 8 standards, run tests before submitting

### 📄 License

This project is open-sourced under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ for AI Agents**

[⭐ Star us on GitHub](https://github.com/gitstq/CloakPilot-CLI) · [🐛 Report Issue](https://github.com/gitstq/CloakPilot-CLI/issues) · [💡 Feature Request](https://github.com/gitstq/CloakPilot-CLI/issues)

</div>
