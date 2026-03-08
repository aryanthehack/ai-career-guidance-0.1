# Data Storage Summary

## Quick Answer: Where is my data saved?

### Local Development (Your Computer)
📁 **File:** `user_data.json`
- Saved on your computer
- Persists between restarts
- Easy to view and backup

### Production (Render/Cloud)
☁️ **Database:** Firebase Firestore
- Saved in Google's cloud
- Persists forever (until you delete it)
- Accessible from anywhere
- Survives app restarts/redeployments

## Why Two Storage Methods?

| Scenario | Storage | Reason |
|----------|---------|--------|
| **Testing locally** | JSON file | Simple, no setup needed |
| **Deployed on Render** | Firestore | Render deletes files on restart |

## How to View Your Data

### Local Development:
1. Open `user_data.json` in text editor
2. Or click "View History" button in app

### Production (Render):
1. Firebase Console → Firestore Database
2. Or click "View History" button in app

## Data Structure in Firestore

```
users (collection)
  └── user_id_123 (document)
      ├── email: "user@example.com"
      ├── created_at: "2024-02-24T10:30:00"
      └── history: [
          {
            timestamp: "2024-02-24T10:30:00",
            result: {
              summary: "...",
              careers: [...],
              fit_scores: {...}
            }
          }
        ]
```

## What Happens When You Deploy to Render?

1. ✅ App starts on Render
2. ✅ Connects to Firebase Firestore
3. ✅ User signs in
4. ✅ Data saved to Firestore (cloud)
5. ✅ App restarts → Data still there!
6. ✅ User can view history anytime

## Migration: Local → Cloud

Your app automatically handles both:
- **Local:** Uses `user_data.json`
- **Cloud:** Uses Firestore

No migration needed! Just deploy and it works.

## Backup Your Data

### Local:
```bash
cp user_data.json user_data_backup.json
```

### Firestore:
1. Firebase Console → Firestore Database
2. Click "..." menu → Export data
3. Or use Firebase CLI: `firebase firestore:export`

## Cost

### Firestore Free Tier:
- ✅ 1 GB storage
- ✅ 50,000 reads/day
- ✅ 20,000 writes/day
- **Perfect for small to medium apps!**

### When to Upgrade:
- More than 100 users/day
- Storing large files (images, videos)
- Need more than 1 GB storage

## Security

### Local:
- Only you can access
- File is in `.gitignore`

### Firestore:
- Firebase Authentication required
- Security rules: Users can only see their own data
- Encrypted in transit and at rest

## Summary

✅ **Local:** Simple JSON file for development
✅ **Production:** Firebase Firestore for permanent storage
✅ **Automatic:** App chooses the right storage
✅ **Secure:** Authentication + security rules
✅ **Free:** Generous free tier
✅ **Scalable:** Grows with your app

Your data is safe and accessible wherever you deploy!
