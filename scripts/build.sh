#!/bin/bash
# 🚀 CloakPilot-CLI 构建脚本

set -e

echo "🕵️ CloakPilot-CLI 构建脚本"
echo "=========================="

# 检查Python版本
echo "📋 检查环境..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python版本: $python_version"

# 创建虚拟环境
echo "📦 创建虚拟环境..."
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
echo "📥 安装依赖..."
pip install --upgrade pip
pip install -e ".[dev]"

# 安装Playwright浏览器
echo "🌐 安装Playwright浏览器..."
playwright install chromium

# 运行代码格式化
echo "🎨 运行代码格式化..."
black src tests
isort src tests

# 运行代码检查
echo "🔍 运行代码检查..."
ruff check src tests
mypy src

# 运行测试
echo "🧪 运行测试..."
pytest tests/ -v --cov=src/cloakpilot_cli --cov-report=term-missing

# 构建分发包
echo "📦 构建分发包..."
python -m build

echo ""
echo "✅ 构建完成!"
echo "📁 分发包位于 dist/ 目录"
