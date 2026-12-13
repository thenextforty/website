// Firebase configuration for Proof-of-Concept
// Replace these placeholder values with your Firebase project credentials from:
// Firebase Console (https://console.firebase.google.com) -> Project Settings -> General -> Your apps -> Web app (</>)

// export const firebaseConfig = {
//   apiKey: "YOUR_API_KEY",
//   authDomain: "YOUR_PROJECT_ID.firebaseapp.com",
//   projectId: "YOUR_PROJECT_ID",
//   storageBucket: "YOUR_PROJECT_ID.appspot.com",
//   messagingSenderId: "YOUR_MESSAGING_SENDER_ID",
//   appId: "YOUR_APP_ID"
// };

export  const firebaseConfig = {
  apiKey: "AIzaSyBufzaxq2g-2by4fSPM09iuj0imM4N1Wu0",
  authDomain: "auth-poc-demo.firebaseapp.com",
  projectId: "auth-poc-demo",
  storageBucket: "auth-poc-demo.firebasestorage.app",
  messagingSenderId: "1358877600",
  appId: "1:1358877600:web:025c628a2785d594910ac5"
};

// Helper function to detect if credentials are configured
export function isFirebaseConfigured() {
  return (
    Boolean(firebaseConfig.apiKey) &&
    firebaseConfig.apiKey !== "YOUR_API_KEY" &&
    Boolean(firebaseConfig.projectId) &&
    firebaseConfig.projectId !== "YOUR_PROJECT_ID"
  );
}

