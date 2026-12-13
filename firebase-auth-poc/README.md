# Google Auth & Protected Page Proof-of-Concept

A lightweight, zero-build proof-of-concept website demonstrating:
1. **Public Welcome Page** (`index.html`)
2. **"Log in with Google"** authentication via Firebase Auth
3. **Protected Page** (`protected.html`) that strictly enforces authentication and displays *"this is protected"*
4. **Email Capture**: Automatically captures and records the user's Google email, profile name, and timestamp into Cloud Firestore upon sign-in (plus an optional lead capture form).
5. **Firebase Free Tier (Spark Plan)**: Completely free, no credit card required.

---

## 📁 File Structure

```text
firebase-auth-poc/
├── index.html              # Public welcome page with Google login button & lead capture
├── protected.html          # Protected page ("this is protected") with route protection
├── app.js                  # Modular Firebase logic (Auth, Firestore, route guards)
├── style.css               # Clean, responsive styles
├── firebase-config.js      # Your Firebase configuration keys (edit this file)
├── firebase-config.example.js # Template reference
├── firestore.rules         # Security rules for Cloud Firestore
└── README.md               # Step-by-step setup guide
```

---

## 🚀 Step-by-Step Setup Guide (5 Minutes)

### Step 1: Create a Free Firebase Project
1. Open the [Firebase Console](https://console.firebase.google.com/).
2. Click **"Add project"** (or **"Create a project"**).
3. Name your project (e.g. `poc-auth-demo`) and click **Continue**.
4. (Optional) Disable Google Analytics for simplicity, then click **Create project**.
5. When ready, click **Continue**. You are on the free **Spark plan** by default.

---

### Step 2: Register a Web App & Copy Config
1. On the project overview page, click the **Web icon** (`</>`) to add a web app.
2. App nickname: `poc-web` (leave "Firebase Hosting" unchecked for now).
3. Click **Register app**.
4. You will see a `firebaseConfig` object looking like this:
   ```javascript
   const firebaseConfig = {
     apiKey: "AIzaSy...",
     authDomain: "poc-auth-demo.firebaseapp.com",
     projectId: "poc-auth-demo",
     storageBucket: "poc-auth-demo.appspot.com",
     messagingSenderId: "123456789...",
     appId: "1:123456789...:web:abc..."
   };
   ```
5. Open `firebase-config.js` in your editor and replace the placeholder values with your config.

---

### Step 3: Enable Google Sign-In
1. In the left sidebar of Firebase Console, click **Build** &rarr; **Authentication**.
2. Click **Get Started**.
3. Under the **Sign-in method** tab, click **Google**.
4. Toggle the **Enable** switch.
5. Choose your email under **Project support email**.
6. Click **Save**.

> **Note on Authorized Domains:**
> Under **Authentication** &rarr; **Settings** &rarr; **Authorized domains**, `localhost` is automatically included. When you later deploy to custom domains or hosting, you can add them here.

---

### Step 4: Enable Cloud Firestore (To Capture Emails)
1. In the left sidebar, click **Build** &rarr; **Firestore Database**.
2. Click **Create database**.
3. Choose a location closest to you (e.g. `nam5 (us-central)`).
4. For security rules, select **Start in test mode** for quick testing (or copy the rules from `firestore.rules` into the **Rules** tab).
5. Click **Create**.

Whenever someone logs in with Google, their profile is automatically written to the `users` collection:
- `users/{uid}`
  - `email`: user's verified Google email
  - `displayName`: user's Google profile name
  - `lastLoginAt`: server timestamp
  - `createdAt`: server timestamp

---

## 💻 Running Locally

Because Google Sign-In uses browser popup authentication, it must run over an HTTP server (not `file://`).

Run this command from the repository root:

```bash
python3 -m http.server 8000 --directory firebase-auth-poc
```

Now open your browser at:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 🔒 Testing the Flow

1. **Visit [http://localhost:8000](http://localhost:8000)**:
   - You see the Welcome page.
2. **Try visiting [http://localhost:8000/protected.html](http://localhost:8000/protected.html) directly while logged out**:
   - The route guard detects you are unauthenticated and immediately redirects back to `index.html?error=unauthorized` showing an access denied message.
3. **Click "Log in with Google"**:
   - The official Google account selection popup appears.
   - Upon choosing your account:
     - Your email and profile info are captured and stored in Cloud Firestore.
     - You are redirected to `protected.html`.
4. **On the Protected Page**:
   - You see **"this is protected"** along with your logged-in Google name, email, and confirmation that your data is stored in Firestore.
5. **Click "Log Out"**:
   - You are signed out and returned to the welcome page.

---

## ☁️ Optional: Deploying to Free Firebase Hosting

When you want to put this live on the web for free:

```bash
# 1. Install Firebase CLI (if not already installed)
npm install -g firebase-tools

# 2. Login to your Google account
firebase login

# 3. Inside the firebase-auth-poc folder:
cd firebase-auth-poc
firebase init hosting
# - Select your existing Firebase project
# - What do you want to use as your public directory? . (current directory)
# - Configure as single-page app? No
# - Set up automatic builds and deploys with GitHub? No

# 4. Deploy!
firebase deploy --only hosting
```

You'll receive a free live `https://<your-project>.web.app` URL with SSL included.

