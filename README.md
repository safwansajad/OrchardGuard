# 🍎 OrchardGuard

**AI-Powered Decision Support System for Apple Farmers in Kashmir**

OrchardGuard is an Android application that helps apple farmers protect their crops through:
- 📸 **Disease Detection** - Identify leaf diseases using machine learning
- 🌤️ **Weather Risk Alerts** - Real-time frost and disease risk warnings
- 💡 **Smart Recommendations** - Actionable farming advice based on conditions

---

## 🎯 Project Overview

**Target Users:** Apple farmers and orchard managers in Kashmir

**Problem Solved:** Farmers need quick answers to "Is my crop at risk today and what should I do?"

**Solution:** Android-first, offline-capable app combining ML and weather intelligence

---

## 📱 Features

### 1. Apple Leaf Disease Detection
- Capture leaf images using phone camera
- Instant ML-powered disease identification
- Confidence scores and severity levels
- Treatment recommendations

**Detects:**
- Apple Scab
- Powdery Mildew  
- Cedar Apple Rust
- Black Rot
- Healthy leaves

### 2. Weather-Based Risk Alerts
- Frost risk warnings
- Disease infection conditions
- Humidity-based alerts
- Location-based forecasts

### 3. Action Recommendations
- Spray timing guidance
- Material requirements
- Priority-based actions
- Simple farmer-friendly language

---

## 🏗️ Architecture

### Mobile App (Android)
- **Language:** Kotlin
- **Architecture:** MVVM
- **Key Libraries:**
  - CameraX (image capture)
  - TensorFlow Lite (ML inference)
  - Retrofit (API calls)
  - Room (local database)

### Backend API (Python)
- **Framework:** FastAPI
- **Responsibilities:**
  - Disease prediction
  - Risk assessment
  - Weather integration
  - Recommendation generation

---

## 📂 Project Structure

```
OrchardGuard/
├── backend/                    # Python FastAPI backend
│   ├── app/
│   │   ├── routes/            # API endpoints
│   │   ├── ml/                # ML models
│   │   └── utils/             # Utilities
│   ├── models/                # TFLite model files
│   └── requirements.txt
│
├── com.orchardguard.app/      # Android app (Kotlin)
│   ├── ui/                    # UI screens
│   ├── viewmodel/             # ViewModels
│   ├── data/                  # Data layer
│   └── ml/                    # On-device ML
│
└── IMPLEMENTATION_STATUS.md   # Current progress
```

---

## 🚀 Getting Started

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Run the server:**
   ```bash
   # Windows PowerShell
   .\run.ps1
   
   # Linux/Mac
   ./run.sh
   ```

3. **Access API documentation:**
   - Open: http://localhost:8000/docs

### Android App Setup (Coming Soon)

> Android app development is in progress. Backend API is ready for integration.

---

## 📊 Current Status

✅ **Completed:**
- Backend API implementation
- Disease detection endpoint
- Risk assessment system
- Recommendation engine
- Docker containerization
- API documentation

⏳ **In Progress:**
- ML model training
- Android app development

📅 **Planned:**
- Weather API integration
- Offline mode
- Multi-language support
- Testing & deployment

See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for detailed progress.

---

## 🧪 Testing

### Test the Backend API
```bash
cd backend
python test_api.py
```

### Manual API Testing
```bash
# Health check
curl http://localhost:8000/health

# Get risk assessment
curl -X POST http://localhost:8000/api/risk/assess \
  -H "Content-Type: application/json" \
  -d '{"latitude": 34.08, "longitude": 74.79, "crop_stage": "growing"}'
```

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| Mobile App | Kotlin + Android SDK |
| UI Framework | Android Views / Jetpack Compose |
| ML Framework | TensorFlow Lite |
| Backend | FastAPI (Python) |
| Database | Room (SQLite) |
| API Client | Retrofit |
| Image Processing | CameraX, OpenCV |
| Deployment | Docker |

---

## 🎓 Development Phases

### Phase 1: Backend Foundation ✅
- FastAPI server setup
- API endpoints
- Mock data for testing

### Phase 2: ML Model Training 🔄
- Dataset collection
- CNN model training
- TFLite conversion

### Phase 3: Android App 📱
- UI implementation
- Camera integration
- API connectivity

### Phase 4: Integration 🔗
- Connect app to backend
- Offline support
- Performance optimization

### Phase 5: Deployment 🚀
- Cloud deployment
- Testing
- User training

---

## 📖 Documentation

- **Backend API:** [backend/README.md](backend/README.md)
- **API Docs:** http://localhost:8000/docs (when running)
- **Implementation Status:** [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md)
- **Project Handoff:** See project documentation

---

## 🔐 Environment Setup

1. **Copy example environment file:**
   ```bash
   cd backend
   cp .env.example .env
   ```

2. **Add your API keys:**
   ```
   WEATHER_API_KEY=your_openweathermap_key
   ```

---

## 🤝 Contributing

This is a project in active development. Key areas for contribution:
- ML model training and optimization
- Android UI/UX improvements
- Agricultural domain expertise
- Testing and validation

---

## 📄 License

MIT License - See LICENSE file for details

---

## 👥 Team

Developed for apple farmers in Kashmir as a decision support tool.

---

## 📞 Support

For issues and questions:
- Check the API documentation at `/docs`
- Review [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md)
- Consult backend README for troubleshooting

---

**Built with ❤️ for Kashmir's apple farming community**
