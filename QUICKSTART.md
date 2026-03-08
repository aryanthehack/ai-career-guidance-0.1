# Quick Start Guide - AI Career Guidance with Login System

## What's New?

Your AI Career Guidance app now has:
- ✅ Google Authentication (Firebase)
- ✅ User profile display
- ✅ Save career analysis to user history
- ✅ Secure backend with token verification
- ✅ User data storage

## Setup Steps

### 1. Install Dependencies

```bash
cd ai-career-guidance
pip install -r requirements.txt
```

### 2. Configure Firebase

Follow the detailed instructions in `FIREBASE_SETUP.md`:
- Create Firebase project
- Enable Google authentication
- Get Firebase config for frontend
- Download service account key for backend
- Update configuration files

### 3. Run the Application

```bash
python app.py
```

The app will run on `http://localhost:5000`

## How It Works

### User Flow:

1. **Landing Page**: User sees a sign-in screen
2. **Google Sign-In**: Click "Sign in with Google" button
3. **Authentication**: Firebase handles the OAuth flow
4. **Dashboard**: After login, user sees their profile and can use the app
5. **Career Analysis**: User describes their interests and gets AI recommendations
6. **Save History**: User can save their analysis results
7. **Data Storage**: Results are stored with user ID in `user_data.json`

### Backend Endpoints:

- `GET /` - Serves the main page
- `POST /ask` - Analyzes career path (no auth required)
- `POST /save_history` - Saves analysis to user history (requires auth)
- `POST /get_history` - Retrieves user's saved history (requires auth)

## File Structure

```
ai-career-guidance/
├── app.py                          # Flask backend with Firebase auth
├── templates/
│   └── index.html                  # Frontend with Firebase auth UI
├── static/
│   └── style.css                   # Styles
├── .env                            # API keys (Gemini)
├── firebase-service-account.json   # Firebase credentials (DO NOT COMMIT)
├── user_data.json                  # User data storage (auto-created)
├── requirements.txt                # Python dependencies
├── FIREBASE_SETUP.md              # Detailed Firebase setup
└── QUICKSTART.md                  # This file
```

## Security Notes

⚠️ **Important**: Never commit these files to Git:
- `firebase-service-account.json`
- `.env`
- `user_data.json`

They're already in `.gitignore` for protection.

## Testing Without Firebase

If you want to test the career analysis without setting up Firebase:
1. Comment out the `@verify_token` decorator in `app.py`
2. The `/ask` endpoint works without authentication
3. The save/history features require Firebase

## Upgrading to Database

Currently, user data is stored in `user_data.json`. For production, consider:
- SQLite (simple, file-based)
- PostgreSQL (robust, scalable)
- MongoDB (flexible, document-based)
- Firebase Firestore (cloud, real-time)

## Troubleshooting

### "Firebase not configured" error
- Ensure `firebase-service-account.json` exists
- Check file permissions

### Authentication popup blocked
- Allow popups in your browser
- Try a different browser (Chrome/Edge recommended)

### "Invalid token" error
- Token might be expired
- Try logging out and back in
- Check Firebase project settings

## Next Steps

1. Add user history viewing page
2. Implement data export feature
3. Add email notifications
4. Create admin dashboard
5. Deploy to production (Heroku, AWS, etc.)

## Support

For issues:
1. Check `FIREBASE_SETUP.md` for configuration help
2. Review browser console for errors
3. Check Flask logs for backend errors
