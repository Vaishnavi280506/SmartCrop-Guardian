# SmartCrop Guardian 🌱

SmartCrop Guardian is an AI-powered crop disease detection and monitoring platform designed to help farmers identify crop diseases, monitor environmental risks, and receive preventive recommendations.

## Features

* User Registration & Login (JWT Authentication)
* Crop Image Upload
* AI-Based Disease Detection
* Confidence Score & Recommendations
* Weather Forecast Integration
* Global Crop Risk Map
* Farmer Profile Management
* Responsive Dashboard

## Tech Stack

### Frontend

* HTML
* CSS
* JavaScript
* Leaflet.js

### Backend

* FastAPI
* MongoDB
* JWT Authentication
* Python

## Project Structure

SmartCrop-Guardian/

frontend/

* index.html
* login.html
* register.html
* dashboard.html
* image upload.html
* pest detection.html
* riskmap.html
* profile.html
* crop.css
* crop.js

backend/

* app/
* requirements.txt
* .env.example

## Installation

### Backend Setup

1. Navigate to backend folder

```bash
cd SmartCrop-Guardian
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Start server

```bash
uvicorn app.main:app --reload
```

4. Open Swagger Docs

```text
http://127.0.0.1:8000/docs
```

### Frontend Setup

1. Open frontend folder in VS Code

2. Run using Live Server

3. Open

```text
http://127.0.0.1:5500
```

## API Endpoints

### Authentication

POST /api/auth/register

POST /api/auth/login

### Disease Prediction

POST /api/predict/disease

### Weather Forecast

POST /api/weather/forecast

### Alerts

GET /api/alerts/

POST /api/alerts/

### History

GET /api/history/scans

## Screens

* Dashboard
* Image Upload
* Pest Detection
* Risk Map
* Profile

## Future Improvements

* Scan History UI
* Real-Time Alerts
* Advanced Disease Models
* Farmer Analytics

## Developed By

Vaishnavi Vingale - Frontend
Dipti Sharma - Backend

SmartCrop Guardian - AI Powered Agriculture Monitoring Platform 🌱
