# TodoMaster Application Makefile
# Supports backend and frontend development workflow

# Virtual environment variables
VENV_DIR = .venv
VENV_ACTIVATE = $(VENV_DIR)/bin/activate
PYTHON = $(VENV_DIR)/bin/python
PIP = $(VENV_DIR)/bin/pip

.PHONY: help install start stop restart status clean test build dev logs venv

# Default target
help:
	@echo "TodoMaster Development Commands:"
	@echo ""
	@echo "Setup:"
	@echo "  make venv        Create Python virtual environment"
	@echo "  make install     Install all dependencies (backend + frontend)"
	@echo ""
	@echo "Development:"
	@echo "  make dev         Start both backend and frontend in development mode"
	@echo "  make start       Start backend server in production mode"
	@echo "  make stop        Stop all running servers"
	@echo "  make restart     Restart backend server"
	@echo "  make status      Show running processes"
	@echo ""
	@echo "Testing:"
	@echo "  make test        Run all tests (backend + frontend)"
	@echo "  make test-be     Run backend tests only"
	@echo "  make test-fe     Run frontend tests only"
	@echo "  make test-e2e    Run end-to-end tests"
	@echo ""
	@echo "Build:"
	@echo "  make build       Build frontend for production"
	@echo "  make build-fe    Build frontend only"
	@echo ""
	@echo "Utilities:"
	@echo "  make logs        Show backend server logs"
	@echo "  make clean       Clean build files and caches"
	@echo "  make clean-all   Deep clean (including venv and node_modules)"
	@echo "  make deps        Check dependency status"
	@echo "  make env-check   Check development environment"

# Virtual environment setup
venv:
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "🐍 Creating Python virtual environment..."; \
		python3 -m venv $(VENV_DIR); \
		echo "✅ Virtual environment created at $(VENV_DIR)"; \
	else \
		echo "ℹ️  Virtual environment already exists"; \
	fi

# Installation
install: venv install-be install-fe
	@echo "✅ All dependencies installed successfully!"

install-be: venv
	@echo "📦 Installing backend dependencies..."
	@. $(VENV_ACTIVATE) && cd backend && pip install -r requirements.txt

install-fe:
	@echo "📦 Installing frontend dependencies..."
	@cd frontend && npm install

# Development servers
dev: venv
	@echo "🚀 Starting development servers..."
	@echo "Backend will run on http://localhost:8000"
	@echo "Frontend will run on http://localhost:3000"
	@echo "Press Ctrl+C to stop both servers"
	@trap 'make stop' INT; \
	(cd backend && . ../$(VENV_ACTIVATE) && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 > ../backend.log 2>&1 & echo $$! > ../backend.pid) & \
	(cd frontend && npm run dev > ../frontend.log 2>&1 & echo $$! > ../frontend.pid) & \
	echo "✅ Servers starting... Check logs with 'make logs'" && \
	sleep 3 && make status && \
	wait

# Production server management
start: venv
	@echo "🚀 Starting backend server in production mode..."
	@cd backend && . ../$(VENV_ACTIVATE) && uvicorn app.main:app --host 0.0.0.0 --port 8000 > ../backend.log 2>&1 & echo $$! > ../backend.pid
	@sleep 2
	@make status

stop:
	@echo "🛑 Stopping servers..."
	@if [ -f backend.pid ]; then \
		kill `cat backend.pid` 2>/dev/null && rm -f backend.pid && echo "✅ Backend server stopped"; \
	else \
		echo "ℹ️  Backend server not running"; \
	fi
	@if [ -f frontend.pid ]; then \
		kill `cat frontend.pid` 2>/dev/null && rm -f frontend.pid && echo "✅ Frontend server stopped"; \
	else \
		echo "ℹ️  Frontend server not running"; \
	fi
	@pkill -f "uvicorn app.main:app" 2>/dev/null || true
	@pkill -f "npm run dev" 2>/dev/null || true

restart: stop
	@sleep 1
	@make start

status:
	@echo "📊 Server Status:"
	@echo "==============="
	@if [ -f backend.pid ] && ps -p `cat backend.pid` > /dev/null 2>&1; then \
		echo "✅ Backend server running (PID: `cat backend.pid`) - http://localhost:8000"; \
	else \
		echo "❌ Backend server not running"; \
	fi
	@if [ -f frontend.pid ] && ps -p `cat frontend.pid` > /dev/null 2>&1; then \
		echo "✅ Frontend server running (PID: `cat frontend.pid`) - http://localhost:3000"; \
	else \
		echo "❌ Frontend server not running"; \
	fi

# Testing
test: test-be test-fe
	@echo "✅ All tests completed!"

test-be: venv
	@echo "🧪 Running backend tests..."
	@cd backend && . ../$(VENV_ACTIVATE) && python -m pytest tests/ -v

test-fe:
	@echo "🧪 Running frontend tests..."
	@cd frontend && npm test

test-e2e: venv
	@echo "🧪 Running end-to-end tests..."
	@echo "⚠️  Make sure backend server is running first!"
	@. $(VENV_ACTIVATE) && python test_e2e.py

# Building
build: build-fe
	@echo "🏗️  Build completed!"

build-fe:
	@echo "🏗️  Building frontend for production..."
	@cd frontend && npm run build

# Utilities
logs:
	@echo "📋 Server Logs:"
	@echo "=============="
	@echo ""
	@echo "📄 Backend logs (last 20 lines):"
	@echo "--------------------------------"
	@if [ -f backend.log ]; then tail -20 backend.log; else echo "No backend logs found"; fi
	@echo ""
	@echo "📄 Frontend logs (last 20 lines):"
	@echo "---------------------------------"
	@if [ -f frontend.log ]; then tail -20 frontend.log; else echo "No frontend logs found"; fi

logs-follow:
	@echo "📋 Following server logs (Ctrl+C to exit)..."
	@if [ -f backend.log ]; then tail -f backend.log; else echo "No backend logs to follow"; fi

clean:
	@echo "🧹 Cleaning build files and caches..."
	@rm -rf backend/__pycache__/ backend/**/__pycache__/
	@rm -rf frontend/node_modules/.cache/
	@rm -rf frontend/dist/
	@rm -f *.log *.pid
	@echo "✅ Cleanup completed!"

clean-all: clean
	@echo "🧹 Deep cleaning (including virtual environment)..."
	@rm -rf $(VENV_DIR)
	@rm -rf frontend/node_modules/
	@echo "✅ Deep cleanup completed!"

deps: venv
	@echo "📋 Dependency Status:"
	@echo "==================="
	@echo ""
	@echo "🐍 Python dependencies (virtual env):"
	@. $(VENV_ACTIVATE) && cd backend && pip list | grep -E "(fastapi|tortoise|bcrypt|pydantic|uvicorn)"
	@echo ""
	@echo "📦 Node.js dependencies:"
	@cd frontend && npm list --depth=0 | grep -E "(react|vite|axios|tailwindcss)" || true

# Database management
db-reset:
	@echo "🗄️  Resetting database..."
	@rm -f backend/db.sqlite3
	@echo "✅ Database reset completed!"

# Health check
health:
	@echo "🏥 Health Check:"
	@echo "==============="
	@curl -s http://localhost:8000/ > /dev/null && echo "✅ Backend server responding" || echo "❌ Backend server not responding"
	@curl -s http://localhost:3000/ > /dev/null && echo "✅ Frontend server responding" || echo "❌ Frontend server not responding"

# Quick commands for common workflows
quick-start: install start
	@echo "🎉 TodoMaster is ready! Visit http://localhost:8000 for API docs"

quick-dev: install dev

# Environment check
env-check:
	@echo "🔍 Environment Check:"
	@echo "===================="
	@(python3 --version >/dev/null 2>&1 && echo "✅ Python3 available" || echo "❌ Python3 not found")
	@(node --version >/dev/null 2>&1 && echo "✅ Node.js available" || echo "❌ Node.js not found")
	@(npm --version >/dev/null 2>&1 && echo "✅ npm available" || echo "❌ npm not found")
	@if [ -d "$(VENV_DIR)" ]; then \
		echo "✅ Virtual environment exists"; \
		. $(VENV_ACTIVATE) && echo "✅ Virtual environment activated"; \
	else \
		echo "❌ Virtual environment not found - run 'make venv'"; \
	fi