# ☁️ Cloud File Storage System (Mini Google Drive)

A cloud-based file storage system built using **AWS S3**, **Flask**, and **HTML/CSS**.  
This project allows users to upload, list, and download files securely from the cloud.

---

## 🚀 Features
- Upload files to AWS S3
- List all uploaded files
- Download files using secure pre-signed URLs
- Clean and modern UI
- Role-based AWS access (no hardcoded credentials)

---

## 🛠️ Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Flask)
- Cloud: AWS S3
- Tools: Git, GitHub

---

## 📂 Project Structure
CloudFileStorage/
├── backend/
│ ├── app.py
│ ├── config.py
│ └── requirements.txt
├── frontend/
│ ├── dashboard.html
│ └── style.css
├── .gitignore
└── README.md


---

## ▶️ How to Run the Project

### 1️⃣ Backend
```bash
cd backend
pip3 install -r requirements.txt
python3 app.py

backend runs on 
http://127.0.0.1:5001

frontend runs on
cd frontend
python3 -m http.server 8080
http://127.0.0.1:8080/dashboard.html



☁️ AWS Configuration

Uses AWS S3 for file storage
Access managed using AWS Academy / Lab role
No AWS keys stored in code


🎓 Academic Use

This project is developed as part of a BCA Cloud Computing mini project.


👨‍💻 Author

Om Upadhye
BCA Student | Cloud Computing Enthusiast

Save and exit.

---

# 🧑‍💻 STAGE 5: INITIALIZE GIT

Make sure you are in **CloudFileStorage** folder:

```bash
cd ~/CloudFileStorage
