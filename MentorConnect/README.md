# MentorConnect
Express API prototype for mentor/mentee registration, role-aware login, JWT sessions, and a development OTP step.

Run: `cd server && npm install && JWT_SECRET="replace-me" npm start`. Port 4100. Routes: `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/verify-otp`, `GET /api/me`.

For demo purposes the OTP is returned in the login response. Production must deliver OTPs through a verified provider, persist users securely, rate-limit requests, and store secrets outside source control.