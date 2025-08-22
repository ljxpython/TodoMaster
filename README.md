# TodoMaster

智能待办事项和任务管理应用程序

## 🚀 快速开始

### 环境要求
- Python 3.10+
- Node.js 16+
- npm

### 一键启动

```bash
# 检查环境
make env-check

# 创建虚拟环境并安装所有依赖
make install

# 启动后端服务器 (推荐)
make start

# 或者开发模式 (同时启动前后端)
make dev
```

### 验证安装

服务启动后，您可以：

1. **测试API**: 访问 http://localhost:8000/docs 查看API文档
2. **测试注册**: 使用curl测试用户注册

```bash
# 测试用户注册API
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123","full_name":"Test User"}'
```

### 可用命令

```bash
make help         # 查看所有可用命令
make install      # 安装依赖
make dev          # 开发模式
make start        # 启动后端
make stop         # 停止服务
make restart      # 重启服务
make status       # 查看状态
make test         # 运行测试
make logs         # 查看日志
make clean        # 清理文件
```

### 服务地址

- 后端API: http://localhost:8000
- 前端应用: http://localhost:3000
- API文档: http://localhost:8000/docs

## 项目结构

- `backend/` - FastAPI 后端服务
- `frontend/` - React 前端应用
- `docs/` - 项目文档
- `test_e2e.py` - 端到端测试

## ✅ 已实现功能

**后端API (FastAPI)**
- ✅ 用户注册端点 (`POST /auth/register`)
- ✅ 密码加密 (bcrypt)
- ✅ 数据验证 (Pydantic)
- ✅ 错误处理
- ✅ 数据库集成 (Tortoise-ORM)
- ✅ API文档 (Swagger)

**前端应用 (React)**
- ✅ 用户注册页面
- ✅ 表单验证
- ✅ 响应式设计 (Tailwind CSS)
- ✅ 用户反馈
- ✅ 路由导航

**开发环境**
- ✅ Python虚拟环境
- ✅ Makefile命令
- ✅ 服务器启停管理
- ✅ 日志监控

## 📝 开发说明

**项目状态**: MVP开发完成 ✅

- 此项目使用BMAD框架进行管理
- 用户注册功能已完整实现并通过QA审核
- 后端服务器可正常启动和接受请求
- 前端框架已搭建（需要手动启动）

**注意**: 单元测试需要修复（测试框架版本兼容性问题），但核心功能正常运行。