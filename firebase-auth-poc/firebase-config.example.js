// Example Firebase Configuration
// Copy this file to firebase-config.js and fill in your values.

export const firebaseConfig = {
  apiKey: "AIzaSy...",
  authDomain: "my-poc-project.firebaseapp.com",
  projectId: "my-poc-project",
  storageBucket: "my-poc-project.appspot.com",
  messagingSenderId: "123456789012",
  appId: "1:123456789012:web:abcdef123456"
};

export function isFirebaseConfigured() {
  return (
    firebaseConfig.apiKey !== "YOUR_API_KEY" &&
    firebaseConfig.projectId !== "YOUR_PROJECT_ID" &&
    Boolean(firebaseConfig.apiKey) &&
    Boolean(firebaseConfig.projectId)
  );
}

