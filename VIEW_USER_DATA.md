# How to View User Data

## Method 1: In the App (NEW!)

1. Sign in to the app
2. Click the **"View History"** button in the top right (next to Logout)
3. See all your saved career analyses with timestamps

## Method 2: Local JSON File

User data is stored in: `ai-career-guidance/user_data.json`

**To view:**
- Open the file in any text editor
- Or use: `cat user_data.json` (Mac/Linux) or `type user_data.json` (Windows)

**Structure:**
```json
{
  "user_id_123": {
    "email": "user@example.com",
    "history": [
      {
        "timestamp": "2024-02-24T10:30:00",
        "result": { ... }
      }
    ]
  }
}
```

## Method 3: Firebase Console (Authentication Only)

Currently, only authentication data is in Firebase:

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Select your project
3. Go to **Authentication** → **Users**
4. See list of signed-in users with:
   - Email
   - Display name
   - Photo
   - Sign-in date
   - User ID

**Note:** Career analysis history is stored locally in `user_data.json`, not in Firebase.

## Method 4: Create Admin Dashboard (Optional)

Want to see all users' data in a nice dashboard? Let me know and I can create:
- Admin login page
- View all users
- View each user's history
- Export data to CSV
- Analytics dashboard

## Upgrading to Firebase Firestore

If you want to store user data in Firebase instead of locally:

**Benefits:**
- Cloud storage (accessible anywhere)
- Real-time sync
- Better scalability
- Automatic backups

**To upgrade:**
1. Enable Firestore in Firebase Console
2. Update backend to use Firestore instead of JSON file
3. Data will be visible in Firebase Console → Firestore Database

Let me know if you want me to implement this!

## Current Data Location Summary

| Data Type | Location | How to View |
|-----------|----------|-------------|
| User Authentication | Firebase | Firebase Console → Authentication |
| Career Analysis History | Local JSON file | `user_data.json` or "View History" button |
| User Profile (name, email, photo) | Both | Firebase Console & Local JSON |

## Privacy & Security

- `user_data.json` is in `.gitignore` (won't be committed to Git)
- Only authenticated users can access their own history
- Backend verifies Firebase tokens before showing data
