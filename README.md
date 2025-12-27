# 🔐 SECURE MESSAGING SYSTEM  
### Flask + TinyDB Based Encrypted Communication Platform


<img width="1920" height="1080" alt="1" src="https://github.com/user-attachments/assets/c17c6159-eac3-405b-af65-c00c48a3fbee" />
<img width="1920" height="1080" alt="2" src="https://github.com/user-attachments/assets/e6034160-163d-4dd0-a0a1-814fb5f71683" />
<img width="1920" height="1080" alt="3" src="https://github.com/user-attachments/assets/9f449ef5-c5f9-4f4c-83f6-4f8021b7fd41" />
<img width="1920" height="1080" alt="4" src="https://github.com/user-attachments/assets/88e3d5bf-befa-4c4c-a1bb-03d659c8a4ca" />
<img width="1920" height="1080" alt="5" src="https://github.com/user-attachments/assets/9fed5ec8-b590-49e9-948c-0618409ece24" />



A lightweight secure messaging web application built using Python Flask and TinyDB, featuring user authentication, role-based access control (RBAC), and encrypted message storage.

This project is designed for educational purposes, mini-projects, and learning secure backend concepts.

🚀 Features

👤 User Registration & Login

🔑 Session-based Authentication

🛡️ Role-Based Access Control (Admin / User)

🔒 Message Encryption (XOR-based – educational)

📥 Inbox for received messages

✉️ Secure message sending

🧑‍💼 Admin dashboard to view all messages

⚡ Lightweight JSON-based database (TinyDB)

🛠️ Tech Stack
Layer	Technology
Backend	Python, Flask
Database	TinyDB (JSON-based)
Frontend	HTML, Bootstrap
Server	Gunicorn
Deployment	Render
Version Control	Git & GitHub
📂 Project Structure
secure-messaging-app/
│
├── app.py
├── database.json
├── requirements.txt
├── Procfile
├── README.md
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── home.html
│   ├── inbox.html
│   ├── send.html
│   └── admin.html
│
└── static/

⚙️ Installation & Setup (Local)
1️⃣ Clone the Repository
git clone https://github.com/your-username/secure-messaging-app.git
cd secure-messaging-app

2️⃣ Create Virtual Environment (Optional)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Application
python app.py


Open browser:

http://127.0.0.1:5000

🌍 Deployment (Render)

Push project to GitHub

Create a New Web Service on Render

Use these settings:

Build Command

pip install -r requirements.txt


Start Command

gunicorn app:app


Add Environment Variable:

SECRET_KEY = your-random-secret

🔐 Security Notes

Messages are encrypted using XOR encryption

XOR is used only for learning purposes

Not suitable for real-world cryptographic security

Secret keys should be stored in environment variables

👑 Default Admin Account
Username	Password
admin	admin

⚠️ Change credentials after first login in real usage

⚠️ Limitations

TinyDB resets data on redeploy (stateless hosting)

No password hashing (educational simplicity)

No HTTPS enforcement (handled by Render)

🎯 Learning Outcomes

Flask routing & templating

Session management

Role-based authorization

Basic encryption concepts

Deploying Flask apps to cloud platforms

GitHub project structuring

📌 Future Enhancements

✅ Password hashing (bcrypt)

🔐 AES-based encryption

🗄️ PostgreSQL / MongoDB integration

📧 Email notifications

🔍 Message search

📊 Admin analytics

📄 License

This project is licensed for educational and academic use.

🙌 Author

Avinash Kumar
Fresher Web Developer | Backend Enthusiast
Built with ❤️ using Flask
