
# 🔐 SECURE MESSAGING SYSTEM  
### Flask + TinyDB Based Encrypted Communication Platform

<p align="center">
  <img src="https://img.shields.io/badge/Backend-Flask-blue">
  <img src="https://img.shields.io/badge/Database-TinyDB-green">
  <img src="https://img.shields.io/badge/Deployment-Render-purple">
  <img src="https://img.shields.io/badge/Status-Active-success">
</p>

---

## 📸 Screenshots

<p align="center">
  <img src="https://github.com/user-attachments/assets/c17c6159-eac3-405b-af65-c00c48a3fbee" width="90%" />
  <br/><br/>
  <img src="https://github.com/user-attachments/assets/e6034160-163d-4dd0-a0a1-814fb5f71683" width="90%" />
  <br/><br/>
  <img src="https://github.com/user-attachments/assets/9f449ef5-c5f9-4f4c-83f6-4f8021b7fd41" width="90%" />
  <br/><br/>
  <img src="https://github.com/user-attachments/assets/88e3d5bf-befa-4c4c-a1bb-03d659c8a4ca" width="90%" />
  <br/><br/>
  <img src="https://github.com/user-attachments/assets/9fed5ec8-b590-49e9-948c-0618409ece24" width="90%" />
</p>

---

## 📝 Project Overview

A lightweight **secure messaging web application** built using **Python Flask** and **TinyDB**, featuring:

- User authentication  
- Role-Based Access Control (RBAC)  
- Encrypted message storage  

This project is designed for **educational purposes**, **mini-projects**, and learning **secure backend development concepts**.

---

## 🚀 Features

- 👤 User Registration & Login  
- 🔑 Session-based Authentication  
- 🛡️ Role-Based Access Control (Admin / User)  
- 🔒 Message Encryption (XOR-based – educational)  
- 📥 Inbox for received messages  
- ✉️ Secure message sending  
- 🧑‍💼 Admin dashboard to view all messages  
- ⚡ Lightweight JSON-based database (TinyDB)  

---

## 🛠️ Tech Stack

| Layer | Technology |
|-----|-----------|
| Backend | Python, Flask |
| Database | TinyDB (JSON-based) |
| Frontend | HTML, Bootstrap |
| Server | Gunicorn |
| Deployment | Render |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```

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

````

---

## ⚙️ Installation & Setup (Local)

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/secure-messaging-app.git
cd secure-messaging-app
````

### 2️⃣ Create Virtual Environment (Optional)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 🌍 Deployment (Render)

1. Push the project to GitHub
2. Create a **New Web Service** on Render
3. Use the following configuration:

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```

### Environment Variable

```env
SECRET_KEY=your-random-secret
```

---

## 🔐 Security Notes

* Messages are encrypted using **XOR encryption**
* XOR encryption is used **only for learning purposes**
* Not suitable for real-world cryptographic security
* Secret keys should always be stored in **environment variables**

---

## 👑 Default Admin Account

| Username | Password |
| -------- | -------- |
| admin    | admin    |

⚠️ **Change credentials after first login in real usage**

---

## ⚠️ Limitations

* TinyDB resets data on redeploy (stateless hosting)
* No password hashing (educational simplicity)
* HTTPS handled by Render, not application-level

---

## 🎯 Learning Outcomes

* Flask routing & templating
* Session management
* Role-based authorization
* Basic encryption concepts
* Cloud deployment using Render
* GitHub project structuring

---

## 📌 Future Enhancements

* ✅ Password hashing (bcrypt)
* 🔐 AES-based encryption
* 🗄️ PostgreSQL / MongoDB integration
* 📧 Email notifications
* 🔍 Message search
* 📊 Admin analytics dashboard

---

## 📄 License

This project is licensed for **educational and academic use**.

---

## 🙌 Author

**Avinash Kumar**
Fresher Web Developer | Backend Enthusiast

Built with ❤️ using **Flask**



Just tell me 👍
```
