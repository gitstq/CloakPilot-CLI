#!/bin/bash
# 📥 CloakPilot-CLI 安装脚本

set -e

echo "🕵️ CloakPilot-CLI 安装脚本"
echo "=========================="

# 检测操作系统
OS="unknown"
case "$(uname -s)" in
    Linux*)     OS="linux";;
    Darwin*)    OS="macos";;
    CYGWIN*|MINGW*|MSYS*) OS="windows";;
esac

echo "🖥️ 检测到操作系统: $OS"

# 检查Python
echo "📋 检查Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到Python3，请先安装Python 3.10+"
    exit 1
fi

python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python版本: $python_version"

# 检查版本是否>=3.10
if python3 -c 'import sys; exit(0 if sys.version_info >= (3, 10) else 1)'; then
    echo "✅ Python版本符合要求"
else
    echo "❌ Python版本过低，需要3.10+"
    exit 1
fi

# 创建虚拟环境
echo "📦 创建虚拟环境..."
python3 -m venv .venv
source .venv/bin/activate

# 升级pip
echo "📥 升级pip..."
pip install --upgrade pip

# 安装CloakPilot
echo "🚀 安装CloakPilot-CLI..."
pip install -e ".[dev]"

# 安装Playwright浏览器
echo "🌐 安装Playwright Chromium浏览器..."
playwright install chromium

echo ""
echo "✅ 安装完成!"
echo ""
echo "🎉 使用方法:"
echo "   cloakpilot --help          查看帮助"
echo "   cloakpilot init            初始化工作目录"
echo "   cloakpilot quick <url>     快速访问URL"
echo "   cloakpilot tui             启动交互式界面"
echo ""
echo "💡 提示: 运行 'source .venv/bin/activate' 激活虚拟环境"
