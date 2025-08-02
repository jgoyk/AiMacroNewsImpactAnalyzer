# AI Macro News Impact Radar

An AI-powered system for analyzing macro news impact on stocks, providing real-time insights and predictions for investment decisions.

## Features

- **Real-time News Analysis**: Automated collection and processing of news from multiple sources
- **AI-Powered Impact Prediction**: Machine learning models to predict stock price movements
- **Stock Matching**: Intelligent matching of news to relevant stocks with confidence scores
- **Interactive Dashboard**: Modern React-based interface for data visualization
- **Alert System**: Customizable alerts for high-impact news events
- **Backtesting**: Historical performance analysis and model validation

## Tech Stack

### Backend

- **FastAPI**: Modern Python web framework
- **PostgreSQL**: Primary database for structured data
- **MongoDB**: Document store for raw news data
- **Redis**: Caching and session management
- **SQLAlchemy**: ORM for database operations
- **OpenAI API**: AI/ML processing and embeddings
- **Celery**: Background task processing

### Frontend

- **React 18**: Modern UI framework
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Vite**: Fast build tool and dev server
- **Chart.js**: Data visualization
- **React Query**: Server state management

## Project Structure

```
StockProject/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── models/         # Database models
│   │   ├── services/       # Business logic
│   │   ├── ml/            # Machine learning components
│   │   └── config.py      # Configuration
│   ├── requirements.txt    # Python dependencies
│   └── main.py            # Application entry point
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── types/         # TypeScript types
│   │   ├── services/      # API services
│   │   └── hooks/         # Custom React hooks
│   ├── package.json       # Node.js dependencies
│   └── vite.config.ts     # Vite configuration
└── README.md              # This file
```

## Quick Start

### Option 1: Docker Setup (Recommended)

**Prerequisites:**

- Docker Desktop
- Docker Compose

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd StockProject
   ```

2. **Run the setup script**

   **Linux/macOS:**

   ```bash
   chmod +x scripts/setup.sh
   ./scripts/setup.sh
   ```

   **Windows:**

   ```cmd
   scripts\setup.bat
   ```

3. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

### Option 2: Manual Setup

**Prerequisites:**

- Python 3.9+
- Node.js 18+
- PostgreSQL 13+
- Redis 6+
- MongoDB 5+

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd StockProject
   ```

2. **Set up environment variables**

   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

3. **Backend Setup**

   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python scripts/init_db.py
   uvicorn app.main:app --reload
   ```

4. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## Docker Commands

### Development Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Rebuild and start
docker-compose up --build

# View service status
docker-compose ps

# Execute commands in containers
docker-compose exec backend python scripts/test_db.py
docker-compose exec frontend npm run build
```

### Production Commands

```bash
# Start production services
docker-compose -f docker-compose.prod.yml up -d

# View production logs
docker-compose -f docker-compose.prod.yml logs -f

# Stop production services
docker-compose -f docker-compose.prod.yml down

# Rebuild and start production
docker-compose -f docker-compose.prod.yml up --build
```

### Development Workflow

```bash
# Start services in development mode
docker-compose up -d

# View backend logs
docker-compose logs -f backend

# View frontend logs
docker-compose logs -f frontend

# Restart a specific service
docker-compose restart backend

# Access container shell
docker-compose exec backend bash
docker-compose exec frontend sh
```

### Frontend Setup

1. **Install dependencies**:

   ```bash
   cd frontend
   npm install
   ```

2. **Start development server**:

   ```bash
   npm run dev
   ```

3. **Open in browser**:
   Navigate to `http://localhost:3000`

## API Documentation

Once the backend is running, visit:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Development

### Running Tests

**Backend**:

```bash
cd backend
pytest
```

**Frontend**:

```bash
cd frontend
npm test
```

### Code Quality

**Backend**:

```bash
cd backend
black .
flake8 .
```

**Frontend**:

```bash
cd frontend
npm run lint
npm run lint:fix
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
