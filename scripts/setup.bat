@echo off
REM AI Macro News Impact Radar - Development Setup Script (Windows)
REM This script sets up the complete development environment

setlocal enabledelayedexpansion

echo ================================
echo AI Macro News Impact Radar
echo Development Environment Setup
echo ================================
echo.

REM Check if Docker is installed
echo [INFO] Checking Docker installation...
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not installed. Please install Docker Desktop first.
    echo [INFO] Visit: https://docs.docker.com/desktop/install/windows/
    pause
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker Compose is not installed. Please install Docker Compose first.
    echo [INFO] Visit: https://docs.docker.com/compose/install/
    pause
    exit /b 1
)

REM Check if Docker daemon is running
docker info >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker daemon is not running. Please start Docker Desktop first.
    pause
    exit /b 1
)

echo [SUCCESS] Docker and Docker Compose are ready

REM Setup environment variables
echo [INFO] Setting up environment variables...
if not exist .env (
    if exist env.example (
        copy env.example .env >nul
        echo [SUCCESS] Created .env file from env.example
    ) else (
        echo [WARNING] No env.example found, creating basic .env file
        (
            echo # Application settings
            echo APP_NAME=AI Macro News Impact Radar
            echo DEBUG=true
            echo VERSION=1.0.0
            echo.
            echo # Server settings
            echo HOST=0.0.0.0
            echo PORT=8000
            echo.
            echo # Database settings
            echo DATABASE_URL=postgresql://user:password@localhost:5432/macro_news_radar
            echo POSTGRES_USER=user
            echo POSTGRES_PASSWORD=password
            echo POSTGRES_DB=macro_news_radar
            echo POSTGRES_HOST=localhost
            echo POSTGRES_PORT=5432
            echo.
            echo # Redis settings
            echo REDIS_URL=redis://localhost:6379
            echo REDIS_HOST=localhost
            echo REDIS_PORT=6379
            echo REDIS_DB=0
            echo.
            echo # MongoDB settings
            echo MONGODB_URL=mongodb://localhost:27017
            echo MONGODB_DB=macro_news_radar
            echo.
            echo # JWT settings
            echo SECRET_KEY=your-secret-key-here-change-in-production
            echo ALGORITHM=HS256
            echo ACCESS_TOKEN_EXPIRE_MINUTES=30
            echo.
            echo # OpenAI settings
            echo OPENAI_API_KEY=
            echo.
            echo # AWS settings
            echo AWS_ACCESS_KEY_ID=
            echo AWS_SECRET_ACCESS_KEY=
            echo AWS_REGION=us-east-1
            echo AWS_S3_BUCKET=
            echo.
            echo # News API settings
            echo NEWS_API_KEY=
            echo REDDIT_CLIENT_ID=
            echo REDDIT_CLIENT_SECRET=
            echo REDDIT_USER_AGENT=MacroNewsRadar/1.0
        ) > .env
        echo [SUCCESS] Created basic .env file
    )
) else (
    echo [INFO] .env file already exists
)

REM Build and start services
echo [INFO] Building and starting Docker services...

echo [INFO] Building Docker images...
docker-compose build --no-cache
if errorlevel 1 (
    echo [ERROR] Failed to build Docker images
    pause
    exit /b 1
)

echo [INFO] Starting services...
docker-compose up -d
if errorlevel 1 (
    echo [ERROR] Failed to start services
    pause
    exit /b 1
)

echo [SUCCESS] Services started successfully

REM Wait for services to be ready
echo [INFO] Waiting for services to be ready...

echo [INFO] Waiting for PostgreSQL...
set timeout=60
:wait_postgres
docker-compose exec -T postgres pg_isready -U user -d macro_news_radar >nul 2>&1
if errorlevel 1 (
    timeout /t 2 /nobreak >nul
    set /a timeout-=2
    if !timeout! leq 0 (
        echo [ERROR] PostgreSQL failed to start within 60 seconds
        pause
        exit /b 1
    )
    goto wait_postgres
)
echo [SUCCESS] PostgreSQL is ready

echo [INFO] Waiting for Redis...
set timeout=30
:wait_redis
docker-compose exec -T redis redis-cli ping >nul 2>&1
if errorlevel 1 (
    timeout /t 2 /nobreak >nul
    set /a timeout-=2
    if !timeout! leq 0 (
        echo [ERROR] Redis failed to start within 30 seconds
        pause
        exit /b 1
    )
    goto wait_redis
)
echo [SUCCESS] Redis is ready

echo [INFO] Waiting for MongoDB...
set timeout=30
:wait_mongodb
docker-compose exec -T mongodb mongosh --eval "db.adminCommand('ping')" >nul 2>&1
if errorlevel 1 (
    timeout /t 2 /nobreak >nul
    set /a timeout-=2
    if !timeout! leq 0 (
        echo [ERROR] MongoDB failed to start within 30 seconds
        pause
        exit /b 1
    )
    goto wait_mongodb
)
echo [SUCCESS] MongoDB is ready

REM Initialize database
echo [INFO] Initializing database...
docker-compose exec -T backend python scripts/init_db_docker.py
if errorlevel 1 (
    echo [ERROR] Database initialization failed
    pause
    exit /b 1
)
echo [SUCCESS] Database initialized successfully

REM Run tests
echo [INFO] Running database connectivity tests...

echo [INFO] Testing PostgreSQL...
docker-compose exec -T backend python scripts/test_db.py
if errorlevel 1 (
    echo [ERROR] PostgreSQL tests failed
    pause
    exit /b 1
)
echo [SUCCESS] PostgreSQL tests passed

echo [INFO] Testing Redis...
docker-compose exec -T backend python scripts/test_redis.py
if errorlevel 1 (
    echo [ERROR] Redis tests failed
    pause
    exit /b 1
)
echo [SUCCESS] Redis tests passed

echo [INFO] Testing MongoDB...
docker-compose exec -T backend python scripts/test_mongodb.py
if errorlevel 1 (
    echo [ERROR] MongoDB tests failed
    pause
    exit /b 1
)
echo [SUCCESS] MongoDB tests passed

REM Show status
echo [INFO] Checking service status...
docker-compose ps

echo.
echo [SUCCESS] Setup completed successfully!
echo.
echo Services are running at:
echo   Frontend: http://localhost:3000
echo   Backend API: http://localhost:8000
echo   API Documentation: http://localhost:8000/docs
echo   Health Check: http://localhost:8000/health
echo.
echo Useful commands:
echo   View logs: docker-compose logs -f
echo   Stop services: docker-compose down
echo   Restart services: docker-compose restart
echo   Rebuild services: docker-compose up --build
echo.

pause 