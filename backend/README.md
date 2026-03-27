# OrchardGuard Backend API

Backend service for OrchardGuard - Apple Disease Detection and Crop Risk Management System

## Features

- **Disease Detection**: ML-based apple leaf disease classification
- **Risk Assessment**: Weather-based crop risk scoring
- **Actionable Recommendations**: Context-aware farming advice

## Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the Server

```bash
# Development mode
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Using Docker

```bash
# Build image
docker build -t orchardguard-api .

# Run container
docker run -p 8000:8000 orchardguard-api
```

## API Endpoints

### Health Check
```
GET /health
```

### Disease Detection
```
POST /api/disease/predict
Content-Type: multipart/form-data
Body: file (image file)
```

### Risk Assessment
```
POST /api/risk/assess
Content-Type: application/json
Body: {
  "latitude": 34.08,
  "longitude": 74.79,
  "crop_stage": "growing"
}
```

### Get Advice
```
POST /api/advice/generate
Content-Type: application/json
Body: {
  "disease_name": "Apple Scab",
  "disease_confidence": 0.87,
  "frost_risk": "HIGH",
  "humidity": 85
}
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Environment Variables

Create a `.env` file:

```
WEATHER_API_KEY=your_openweathermap_api_key
```

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── routes/              # API endpoints
│   │   ├── disease.py       # Disease detection
│   │   ├── risk.py          # Risk assessment
│   │   └── advice.py        # Recommendations
│   ├── ml/                  # ML models
│   │   ├── disease_model.py # Disease classifier
│   │   └── risk_model.py    # Risk assessment
│   └── utils/               # Utilities
│       └── weather.py       # Weather service
├── models/                  # ML model files
│   └── apple_disease_model.tflite
├── requirements.txt         # Python dependencies
└── Dockerfile              # Container config
```

## Testing

```bash
# Run tests
pytest

# With coverage
pytest --cov=app tests/
```

## Model Training

The TensorFlow Lite model should be trained separately and placed in `models/apple_disease_model.tflite`.

Expected model:
- Input: 224x224x3 RGB image
- Output: 5 classes (Apple Scab, Black Rot, Cedar Apple Rust, Healthy, Powdery Mildew)

## Development Notes

- Mock weather data is used when `WEATHER_API_KEY` is not set
- Mock disease predictions are returned if model file is missing
- CORS is enabled for Android app communication

## License

MIT
