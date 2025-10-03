# 🧠 Sentiment Analysis (FastAPI + Next.js)

This project is a simple **Sentiment Analysis application** where users can submit reviews and get predictions (`Positive`, `Neutral`, `Negative`) in real-time.  
It uses a **custom-trained machine learning model** on dummy/Yelp-like data.

---

## 🚀 Tech Stack

### Backend (Python / FastAPI)
- **Python**: 3.10+  
- **FastAPI**: 0.95+  
- **Uvicorn**: 0.22+  
- **scikit-learn**: 1.2+  
- **pandas**: 1.5+  
- **joblib**: 1.2+  

### Frontend (Next.js / React)
- **Next.js**: 13+ (App Router)  
- **React**: 18+  
- **Tailwind CSS**: 3+  
- **Axios**: 1.4+  

---

## 📂 Project Structure

```
SENTIMENT-ANALYSIS/
│── backend/
│   ├── app/              # FastAPI app (main.py)
│   ├── data/             # Dataset & collected user feedback
│   ├── models/           # Trained model + vectorizer (joblib files)
│   ├── scripts/          # Training & preprocessing scripts
│   ├── splits/           # Train/Val/Test CSVs
│   ├── requirements.txt  # Backend dependencies
│   └── venv/             # Virtual environment (ignored in Git)
│
│── frontend/
│   ├── src/              # Next.js frontend code
│   ├── public/           # Static assets
│   ├── package.json      # Frontend dependencies
│   └── .env.local        # API URL configs
│
└── .gitignore            # Common ignore file for both backend + frontend
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/your-username/sentiment-analysis.git
cd sentiment-analysis
```

---

### 2. Backend Setup (FastAPI)

#### Create virtual environment
```bash
cd backend
python -m venv venv
source venv/bin/activate    # On Mac/Linux
venv\Scripts\activate       # On Windows
```

#### Install dependencies
```bash
pip install -r requirements.txt
```

#### Run preprocessing + training (first time only)
```bash
python scripts/prepare_data.py
python scripts/train_model.py
```

#### Start FastAPI server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend API will run at:  
👉 `http://127.0.0.1:8000`

---

### 3. Frontend Setup (Next.js)

#### Install dependencies
```bash
cd frontend
npm install
```

#### Add `.env.local`
```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

#### Run development server
```bash
npm run dev
```

Frontend will run at:  
👉 `http://localhost:3000`

---

## 🧪 API Endpoints

### Root
```
GET /
Response: { "message": "Welcome to Sentiment Analysis API" }
```

### Predict
```
POST /predict
Body: { "text": "This product is amazing!" }
Response: { "sentiment": "Positive" }
```

---

## 🌟 Features
- Train your own sentiment analysis model (Scikit-learn)  
- REST API with FastAPI  
- Real-time predictions from Next.js frontend  
- User feedback stored for retraining  
- TailwindCSS + Glass UI frontend  

---

## 🔮 Future Enhancements
- Add support for **agents** and continuous learning  
- Improve accuracy with larger Yelp dataset  
- Deploy backend (FastAPI) + frontend (Next.js) with HTTPS  

---

## 📝 License
MIT License – feel free to use, modify, and share.
