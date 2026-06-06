#!/bin/bash
# 🏷️ CloakPilot-CLI 发布脚本

set -e

echo "🕵️ CloakPilot-CLI 发布脚本"
echo "=========================="

# 获取版本号
VERSION=$(grep -oP 'version = "\K[^"]+' pyproject.toml)
echo "📋 当前版本: $VERSION"

# 检查git状态
echo "🔍 检查Git状态..."
if [ -n "$(git status --porcelain)" ]; then
    echo "❌ 工作目录有未提交的更改，请先提交"
    git status
    exit 1
fi

# 运行测试
echo "🧪 运行测试..."
pytest tests/ -v

# 创建标签
echo "🏷️ 创建Git标签..."
git tag -a "v$VERSION" -m "Release v$VERSION"

# 构建分发包
echo "📦 构建分发包..."
python -m build

# 显示分发包
echo ""
echo "📁 分发包:"
ls -lh dist/

echo ""
echo "✅ 发布准备完成!"
echo ""
echo "🚀 下一步操作:"
echo "   1. git push origin v$VERSION    推送标签"
echo "   2. 在GitHub上创建Release"
echo "   3. 上传 dist/ 目录中的文件到Release"
echo ""
