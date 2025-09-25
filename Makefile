# Makefile for TMOE Modern
# Automation for development, testing, and deployment

.PHONY: help install install-dev test lint format clean build docs run

# Default target
help:
	@echo "🚀 TMOE Modern - Development Commands"
	@echo "==================================="
	@echo ""
	@echo "Development:"
	@echo "  install     - Install TMOE Modern"
	@echo "  install-dev - Install in development mode"
	@echo "  run         - Run TMOE Modern TUI"
	@echo "  run-cli     - Run CLI help"
	@echo ""
	@echo "Testing:"
	@echo "  test        - Run all tests"
	@echo "  test-basic  - Run basic tests only"
	@echo "  test-cov    - Run tests with coverage"
	@echo "  test-android - Test Android-specific functionality"
	@echo ""
	@echo "Code Quality:"
	@echo "  lint        - Run linting (flake8)"
	@echo "  format      - Format code (black)"
	@echo "  type-check  - Run type checking (mypy)"
	@echo "  quality     - Run all quality checks"
	@echo ""
	@echo "Documentation:"
	@echo "  docs        - Generate documentation"
	@echo "  docs-serve  - Serve documentation locally"
	@echo ""
	@echo "Build & Deploy:"
	@echo "  build       - Build distribution packages"
	@echo "  clean       - Clean build artifacts"
	@echo "  dist        - Create distribution archive"
	@echo ""
	@echo "Android/Termux:"
	@echo "  termux-setup - Set up Termux environment"
	@echo "  termux-test  - Test on Termux"

# Installation
install:
	@echo "📦 Installing TMOE Modern..."
	pip install .

install-dev:
	@echo "🔧 Installing TMOE Modern in development mode..."
	pip install -e .
	pip install -r requirements.txt
	pip install pytest black flake8 mypy pytest-cov

# Running
run:
	@echo "🚀 Starting TMOE Modern TUI..."
	python -m tmoe_modern.cli

run-cli:
	@echo "📝 TMOE Modern CLI Help..."
	python -m tmoe_modern.cli --help

# Testing
test:
	@echo "🧪 Running all tests..."
	python -m pytest tmoe_modern/tests/ -v

test-basic:
	@echo "🧪 Running basic tests..."
	python tmoe_modern/tests/test_basic.py

test-cov:
	@echo "📊 Running tests with coverage..."
	python -m pytest tmoe_modern/tests/ --cov=tmoe_modern --cov-report=html --cov-report=term

test-android:
	@echo "📱 Testing Android-specific functionality..."
	python -c "from tmoe_modern.core.android_detector import AndroidDetector; d = AndroidDetector(); print(d.get_summary())"

# Code Quality
lint:
	@echo "🔍 Running linting..."
	flake8 tmoe_modern/ --max-line-length=88 --extend-ignore=E203,W503

format:
	@echo "🎨 Formatting code..."
	black tmoe_modern/
	black --check tmoe_modern/ && echo "✅ Code is properly formatted" || echo "❌ Code formatting needed"

type-check:
	@echo "🔍 Running type checking..."
	mypy tmoe_modern/ --ignore-missing-imports

quality: lint type-check
	@echo "✅ All quality checks completed"

# Documentation
docs:
	@echo "📚 Generating documentation..."
	@echo "Documentation is in README.md and CONTRIBUTING.md"
	@echo "API documentation can be generated with sphinx if needed"

docs-serve:
	@echo "🌐 Serving documentation..."
	@echo "Opening README.md in your browser..."
	@which open >/dev/null && open README.md || echo "Open README.md manually"

# Build & Deploy
clean:
	@echo "🧹 Cleaning build artifacts..."
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

build: clean
	@echo "🔨 Building distribution packages..."
	python setup.py sdist bdist_wheel

dist: build
	@echo "📦 Creating distribution archive..."
	tar -czf tmoe-modern-dist.tar.gz dist/
	@echo "✅ Distribution archive created: tmoe-modern-dist.tar.gz"

# Android/Termux specific
termux-setup:
	@echo "📱 Setting up Termux environment..."
	@if [ "$$TERMUX_VERSION" ]; then \
		echo "Detected Termux environment"; \
		pkg update && pkg upgrade -y; \
		pkg install python git proot -y; \
		termux-setup-storage; \
		echo "✅ Termux environment ready"; \
	else \
		echo "⚠️ Not running in Termux"; \
	fi

termux-test:
	@echo "📱 Running Termux-specific tests..."
	@if [ "$$TERMUX_VERSION" ]; then \
		echo "Testing Android detection..."; \
		python -c "from tmoe_modern.core.android_detector import AndroidDetector; d = AndroidDetector(); print('Android:', d.is_android); print('Termux:', d.is_termux)"; \
		echo "Testing container manager..."; \
		python -c "from tmoe_modern.core.container_manager import ContainerManager; c = ContainerManager(); print('Supported distros:', list(c.supported_distros.keys()))"; \
		echo "✅ Termux tests completed"; \
	else \
		echo "⚠️ Not running in Termux - skipping Termux-specific tests"; \
	fi

# Development helpers
dev-setup: install-dev
	@echo "🔧 Development environment setup completed"
	@echo "Run 'make run' to start TMOE Modern"

check: quality test
	@echo "✅ All checks passed - ready for commit"

# Release helpers
pre-release: clean quality test
	@echo "🚀 Pre-release checks completed"
	@echo "Ready for release build"

release: pre-release build
	@echo "🎉 Release build completed"
	@ls -la dist/

# Continuous Integration helpers
ci-test:
	@echo "🤖 Running CI tests..."
	python -m pytest tmoe_modern/tests/ --junitxml=test-results.xml --cov=tmoe_modern --cov-report=xml

ci-quality:
	@echo "🤖 Running CI quality checks..."
	flake8 tmoe_modern/ --max-line-length=88 --extend-ignore=E203,W503 --output-file=flake8-report.txt || true
	mypy tmoe_modern/ --ignore-missing-imports --junit-xml=mypy-report.xml || true

# Performance testing
perf-test:
	@echo "⚡ Running performance tests..."
	@echo "Testing import time..."
	time python -c "import tmoe_modern"
	@echo "Testing Android detection time..."
	time python -c "from tmoe_modern.core.android_detector import AndroidDetector; AndroidDetector()"

# Memory testing
mem-test:
	@echo "💾 Running memory tests..."
	@if which valgrind >/dev/null; then \
		echo "Running with valgrind..."; \
		valgrind --tool=memcheck python -c "import tmoe_modern; from tmoe_modern.core.android_detector import AndroidDetector; AndroidDetector()"; \
	else \
		echo "Valgrind not available - install with: apt install valgrind"; \
		echo "Running basic memory test..."; \
		python -c "import psutil, os; from tmoe_modern.core.android_detector import AndroidDetector; print(f'Memory before: {psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024:.1f} MB'); AndroidDetector(); print(f'Memory after: {psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024:.1f} MB')"; \
	fi

# Debugging helpers
debug:
	@echo "🐛 Debug mode..."
	TMOE_DEBUG=1 python -m tmoe_modern.cli --help

debug-android:
	@echo "📱 Debug Android detection..."
	python -c "\
import os; \
os.environ['TMOE_DEBUG'] = '1'; \
from tmoe_modern.core.android_detector import AndroidDetector; \
detector = AndroidDetector(); \
print('=== Android Detection Debug ==='); \
print(f'uname -o: {os.popen('uname -o').read().strip()}'); \
print(f'TERMUX_VERSION: {os.getenv('TERMUX_VERSION', 'Not set')}'); \
print(f'PREFIX: {os.getenv('PREFIX', 'Not set')}'); \
print(f'Is Android: {detector.is_android}'); \
print(f'Is Termux: {detector.is_termux}'); \
print(f'Device info: {detector.device_info}'); \
print(f'Termux info: {detector.termux_info}'); \
"

# Utility targets
info:
	@echo "📝 TMOE Modern Project Information"
	@echo "================================"
	@echo "Python version: $$(python --version)"
	@echo "Pip version: $$(pip --version)"
	@echo "Platform: $$(uname -a)"
	@if [ "$$TERMUX_VERSION" ]; then echo "Termux version: $$TERMUX_VERSION"; fi
	@echo "Current directory: $$(pwd)"
	@echo "Python path: $$(which python)"

status:
	@echo "📊 TMOE Modern Status"
	@echo "=================="
	@if python -c "import tmoe_modern" 2>/dev/null; then \
		echo "✅ TMOE Modern is installed"; \
		python -c "from tmoe_modern import __version__; print(f'Version: {__version__}')"; \
	else \
		echo "❌ TMOE Modern is not installed"; \
	fi
	@if which tmoe >/dev/null; then \
		echo "✅ tmoe command available"; \
	else \
		echo "❌ tmoe command not available"; \
	fi
