#!/bin/bash

# AI Macro News Impact Radar - Development Setup Script
# This script sets up the complete development environment

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to check Docker and Docker Compose
check_docker() {
    print_status "Checking Docker installation..."
    
    if ! command_exists docker; then
        print_error "Docker is not installed. Please install Docker first."
        print_status "Visit: https://docs.docker.com/get-docker/"
        exit 1
    fi
    
    if ! command_exists docker-compose; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        print_status "Visit: https://docs.docker.com/compose/install/"
        exit 1
    fi
    
    # Check if Docker daemon is running
    if ! docker info >/dev/null 2>&1; then
        print_error "Docker daemon is not running. Please start Docker first."
        exit 1
    fi
    
    print_success "Docker and Docker Compose are ready"
}

# Function to create .env file if it doesn't exist
setup_env() {
    print_status "Setting up environment variables..."
    
    if [ ! -f .env ]; then
        if [ -f env.example ]; then
            cp env.example .env
            print_success "Created .env file from env.example"
        else
            print_warning "No env.example found, creating basic .env file"
            cat > .env << EOF
# Application settings
APP_NAME=AI Macro News Impact Radar
DEBUG=true
VERSION=1.0.0

# Server settings
HOST=0.0.0.0
PORT=8000

# Database settings
DATABASE_URL=postgresql://user:password@localhost:5432/macro_news_radar
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=macro_news_radar
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Redis settings
REDIS_URL=redis://localhost:6379
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# MongoDB settings
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB=macro_news_radar

# JWT settings
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI settings
OPENAI_API_KEY=

# AWS settings
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1
AWS_S3_BUCKET=

# News API settings
NEWS_API_KEY=
REDDIT_CLIENT_ID=
REDDIT_CLIENT_SECRET=
REDDIT_USER_AGENT=MacroNewsRadar/1.0
EOF
            print_success "Created basic .env file"
        fi
    else
        print_status ".env file already exists"
    fi
}

# Function to build and start services
start_services() {
    print_status "Building and starting Docker services..."
    
    # Build images
    print_status "Building Docker images..."
    docker-compose build --no-cache
    
    # Start services
    print_status "Starting services..."
    docker-compose up -d
    
    print_success "Services started successfully"
}

# Function to wait for services to be ready
wait_for_services() {
    print_status "Waiting for services to be ready..."
    
    # Wait for PostgreSQL
    print_status "Waiting for PostgreSQL..."
    timeout=60
    while [ $timeout -gt 0 ]; do
        if docker-compose exec -T postgres pg_isready -U user -d macro_news_radar >/dev/null 2>&1; then
            print_success "PostgreSQL is ready"
            break
        fi
        sleep 2
        timeout=$((timeout - 2))
    done
    
    if [ $timeout -le 0 ]; then
        print_error "PostgreSQL failed to start within 60 seconds"
        exit 1
    fi
    
    # Wait for Redis
    print_status "Waiting for Redis..."
    timeout=30
    while [ $timeout -gt 0 ]; do
        if docker-compose exec -T redis redis-cli ping >/dev/null 2>&1; then
            print_success "Redis is ready"
            break
        fi
        sleep 2
        timeout=$((timeout - 2))
    done
    
    if [ $timeout -le 0 ]; then
        print_error "Redis failed to start within 30 seconds"
        exit 1
    fi
    
    # Wait for MongoDB
    print_status "Waiting for MongoDB..."
    timeout=30
    while [ $timeout -gt 0 ]; do
        if docker-compose exec -T mongodb mongosh --eval "db.adminCommand('ping')" >/dev/null 2>&1; then
            print_success "MongoDB is ready"
            break
        fi
        sleep 2
        timeout=$((timeout - 2))
    done
    
    if [ $timeout -le 0 ]; then
        print_error "MongoDB failed to start within 30 seconds"
        exit 1
    fi
}

# Function to initialize database
init_database() {
    print_status "Initializing database..."
    
    # Run database initialization script
    if docker-compose exec -T backend python scripts/init_db_docker.py; then
        print_success "Database initialized successfully"
    else
        print_error "Database initialization failed"
        exit 1
    fi
}

# Function to run tests
run_tests() {
    print_status "Running database connectivity tests..."
    
    # Test PostgreSQL
    if docker-compose exec -T backend python scripts/test_db.py; then
        print_success "PostgreSQL tests passed"
    else
        print_error "PostgreSQL tests failed"
        exit 1
    fi
    
    # Test Redis
    if docker-compose exec -T backend python scripts/test_redis.py; then
        print_success "Redis tests passed"
    else
        print_error "Redis tests failed"
        exit 1
    fi
    
    # Test MongoDB
    if docker-compose exec -T backend python scripts/test_mongodb.py; then
        print_success "MongoDB tests passed"
    else
        print_error "MongoDB tests failed"
        exit 1
    fi
}

# Function to show status
show_status() {
    print_status "Checking service status..."
    docker-compose ps
    
    echo ""
    print_success "Setup completed successfully!"
    echo ""
    echo -e "${GREEN}Services are running at:${NC}"
    echo -e "  Frontend: ${BLUE}http://localhost:3000${NC}"
    echo -e "  Backend API: ${BLUE}http://localhost:8000${NC}"
    echo -e "  API Documentation: ${BLUE}http://localhost:8000/docs${NC}"
    echo -e "  Health Check: ${BLUE}http://localhost:8000/health${NC}"
    echo ""
    echo -e "${GREEN}Useful commands:${NC}"
    echo -e "  View logs: ${YELLOW}docker-compose logs -f${NC}"
    echo -e "  Stop services: ${YELLOW}docker-compose down${NC}"
    echo -e "  Restart services: ${YELLOW}docker-compose restart${NC}"
    echo -e "  Rebuild services: ${YELLOW}docker-compose up --build${NC}"
    echo ""
}

# Main execution
main() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}AI Macro News Impact Radar${NC}"
    echo -e "${BLUE}Development Environment Setup${NC}"
    echo -e "${BLUE}================================${NC}"
    echo ""
    
    check_docker
    setup_env
    start_services
    wait_for_services
    init_database
    run_tests
    show_status
}

# Run main function
main "$@" 