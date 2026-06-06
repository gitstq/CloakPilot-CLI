# 🕵️ CloakPilot-CLI Makefile

.PHONY: help install dev test lint format clean build release

help:
	@echo "🕵️ CloakPilot-CLI 构建工具"
	@echo ""
	@echo "可用命令:"
	@echo "  make install    安装项目依赖"
	@echo "  make dev        安装开发依赖"
	@echo "  make test       运行测试"
	@echo "  make lint       运行代码检查"
	@echo "  make format     格式化代码"
	@echo "  make clean      清理构建产物"
	@echo "  make build      构建分发包"
	@echo "  make release    准备发布"

install:
	pip install -e "."
	playwright install chromium

dev:
	pip install -e ".[dev]"
	playwright install chromium

test:
	pytest tests/ -v --cov=src/cloakpilot_cli --cov-report=term-missing

lint:
	ruff check src tests
	mypy src

format:
	black src tests
	isort src tests

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .mypy_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

release: test build
	@echo "✅ 发布准备完成"
