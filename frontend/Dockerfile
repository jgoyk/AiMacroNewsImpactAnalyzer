# Multi-stage build for faster development
FROM node:18-alpine AS base

# Set working directory
WORKDIR /app

# Set environment variables
ENV NODE_ENV=development \
    CHOKIDAR_USEPOLLING=true \
    npm_config_cache=/tmp/npm-cache

# Install system dependencies
RUN apk add --no-cache \
    curl \
    git

# Copy package files first for better caching
COPY package*.json ./

# Install dependencies with cache
RUN npm install --cache /tmp/npm-cache \
    && npm cache clean --force

# Development stage
FROM base AS development

# Copy application code
COPY . .

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000 || exit 1

# Default command
CMD ["npm", "run", "dev"] 