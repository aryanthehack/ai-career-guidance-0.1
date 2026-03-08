# 🚀 AI Career Guidance System

An intelligent career counseling web application powered by Google's Gemini AI and Firebase Authentication. Get personalized career recommendations, skill roadmaps, and save your analysis history.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![Firebase](https://img.shields.io/badge/Firebase-Authentication-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🔐 **Google Authentication** - Secure login with Firebase
- 🤖 **AI-Powered Analysis** - Career recommendations using Gemini AI
- 📊 **Career Fit Scores** - Engineering, Medical, Government, Business
- 🗺️ **Personalized Roadmaps** - Step-by-step career guidance
- 💾 **Save History** - Store and view past analyses
- 🎤 **Voice Input** - Speak your interests (Chrome/Edge)
- 📱 **Responsive Design** - Works on all devices

## 🎯 Demo

**Live Demo:** [Coming Soon]

**Screenshots:**
- Login page with Google authentication
- Career analysis dashboard
- History view with saved analyses

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **AI:** Google Gemini API
- **Authentication:** Firebase Auth
- **Database:** Firebase Firestore
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** PythonAnywhere / Railway / Render

## 📋 Prerequisites

- Python 3.8 or higher
- Firebase account
- Google Gemini API key
- Git

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-career-guidance.git
cd ai-career-guidance
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Firebase

1. Create a Firebase project at [Firebase Console](https://console.firebase.google.com/)
2. Enable Google Authentication
3. Download service account key as `firebase-service-account.json`
4. Enable Firestore Database

See `FIREBASE_SETUP.md` for detailed instructions.

### 4. Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Update Firebase Config

Edit `templates/index.html` and replace the Firebase config:

```javascript
const firebaseConfig = {
    apiKey: "YOUR_API_KEY",
    authDomain: "YOUR_PROJECT_ID.firebaseapp.com",
    projectId: "YOUR_PROJECT_ID",
    // ... other config
};
```

### 6. Run the Application

```bash
python app.py
```

Visit `http://localhost:5000`

## 📚 Documentation

- [Firebase Setup Guide](FIREBASE_SETUP.md)
- [Quick Start Guide](QUICKSTART.md)
- [Deployment to PythonAnywhere](DEPLOY_TO_PYTHONANYWHERE.md)
- [Deployment to Railway](DEPLOY_TO_RAILWAY.md)
- [Deployment to Render](DEPLOY_TO_RENDER.md)
- [Deployment Comparison](DEPLOYMENT_COMPARISON.md)
- [Data Storage Guide](DATA_STORAGE_SUMMARY.md)
- [View User Data](VIEW_USER_DATA.md)

## 🌐 Deployment

### Recommended: PythonAnywhere (Free, No Cold Starts)

```bash
# See DEPLOY_TO_PYTHONANYWHERE.md for detailed steps
```

**Why PythonAnywhere?**
- ✅ Free forever
- ✅ No cold starts (instant loading)
- ✅ Always running
- ✅ Perfect for Flask apps

### Alternative: Railway ($5/month)

```bash
# See DEPLOY_TO_RAILWAY.md for detailed steps
```

**Why Railway?**
- ✅ Easiest deployment
- ✅ Auto-deploy from GitHub
- ✅ No cold starts
- ✅ Fast builds

See [DEPLOYMENT_COMPARISON.md](DEPLOYMENT_COMPARISON.md) for full comparison.

## 📁 Project Structure

```
ai-career-guidance/
├── app.py                          # Flask backend
├── templates/
│   └── index.html                  # Frontend UI
├── static/
│   └── style.css                   # Styles
├── requirements.txt                # Python dependencies
├── Procfile                        # Deployment config
├── .env                            # Environment variables (not in Git)
├── firebase-service-account.json   # Firebase credentials (not in Git)
├── user_data.json                  # Local user data (not in Git)
└── README.md                       # This file
```

## 🔒 Security

- ✅ Firebase Authentication for secure login
- ✅ Token-based API authentication
- ✅ Environment variables for sensitive data
- ✅ `.gitignore` protects credentials
- ✅ Firestore security rules

**Important:** Never commit these files:
- `.env`
- `firebase-service-account.json`
- `user_data.json`

## 🎨 Features in Detail

### AI Career Analysis
- Analyzes user interests, skills, and goals
- Provides 3+ personalized career recommendations
- Includes "why suitable" and "future scope" for each career
- Lists required skills and learning roadmap

### Career Fit Scores
- Engineering (0-100%)
- Medical (0-100%)
- Government (0-100%)
- Business (0-100%)

### User History
- Save unlimited career analyses
- View past recommendations
- Track career exploration journey
- Data stored in Firebase Firestore

### Voice Input
- Click microphone button
- Speak your interests
- Automatic speech-to-text
- Supports Chrome and Edge browsers

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Google Gemini AI for career analysis
- Firebase for authentication and database
- Flask framework
- All contributors and users

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/YOUR_USERNAME/ai-career-guidance](https://github.com/YOUR_USERNAME/ai-career-guidance)

## 🐛 Known Issues

- Gemini API may have rate limits on free tier
- Voice input only works in Chrome/Edge browsers
- Cold starts on some free hosting platforms (use PythonAnywhere to avoid)

## 🔮 Future Enhancements

- [ ] Add more career categories
- [ ] Export analysis as PDF
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] Multi-language support
- [ ] Career comparison tool
- [ ] Integration with job boards

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

Made with ❤️ by [Your Name]
