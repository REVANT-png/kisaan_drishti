# KisanDrishti (किसानदृष्टि) 🌱

**AI Eyes for Every Farmer**

KisanDrishti is a production-grade, voice-first agricultural advisory system designed for the 60% of Indian farmers who use basic feature phones.

## 🛠 Tech Stack (v2)

- **AI**: **Google Gemini Pro** (Generative AI)
- **Database**: **Firebase Firestore** (NoSQL)
- **Voice**: **Google Cloud** STT & TTS (Neural Voices)
- **Telephony**: **Twilio** (Voice Webhooks)
- **Weather**: **OpenMeteo** API
- **Backend**: Python 3.11, FastAPI

## 🚀 Key Features

1.  **Missed Call Interactivity**: Built on Twilio programmable voice.
2.  **10+ Languages**: Supports Hindi, Punjabi, Bengali, etc. via Google Voice.
3.  **Strict Safety**: Gemini prompts prevent banned pesticide recommendations.
4.  **Real-Time Context**: Firestore tracks current conversation state.

## ⚡ Quick Start

### Prerequisites
- Docker
- Twilio Account (SID, Token, Phone Number)
- Google Cloud Service Account (`certs/serviceAccountKey.json`)
- Gemini API Key

### 1. Setup Environment
```bash
cp .env.example .env
# Edit .env with your keys
```

### 2. Add Google Credentials
Place your `serviceAccountKey.json` in the `certs/` folder.

### 3. Run
```bash
docker compose up -d
```

### 4. Connect Twilio
Point your Twilio Voice Webhook to:
`https://<your-ngrok-url>/api/v1/telephony/webhook/voice`

## 🧪 Testing

```bash
# Verify Health
curl http://localhost:8000/health
```

## 📄 License

MIT
