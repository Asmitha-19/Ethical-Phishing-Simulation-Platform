# Ethical Phishing Simulation Platform

[![Python Version](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.0-green)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

---

## **Project Overview**

The **Ethical Phishing Simulation Platform** is a **cybersecurity awareness tool** designed to train users to recognize phishing attacks in a safe environment.  
It simulates a realistic login portal, tracks user interactions, and guides users through **best security practices** using an awareness page.  

### **Objectives**

- Educate users about phishing attacks safely
- Monitor user interactions for training evaluation
- Provide a colorful and professional admin dashboard
- Encourage proactive cybersecurity behavior

---

## **Features**

- **Realistic Login Page:** Gradient background, modern UI, password input (not stored)
- **Awareness Page:** Post-simulation tips for avoiding phishing attacks
- **Admin Dashboard:** Displays total clicks, credentials submitted, recent activity, and conversion rate
- **Database Logging:** Tracks username, IP, interaction stage, and timestamp
- **Responsive Design:** Works on desktop and mobile devices

---

## **Screenshots**

**Home Page:**  
![Home](screenshots/home.png)

**Login Page:**  
![Login](screenshots/login.png)

**Awareness Page:**  
![Awareness](screenshots/awareness.png)

**Admin Dashboard:**  
![Dashboard](screenshots/dashboard.png)

---

## **Tech Stack**

| Technology | Purpose |
|------------|---------|
| **Python 3.x** | Backend logic |
| **Flask** | Web framework for routing and templates |
| **SQLite** | Lightweight database to log interactions |
| **HTML / CSS / Bootstrap** | Frontend design and responsiveness |
| **Font Libraries** | Modern fonts (Poppins) for UI consistency |
| **Datetime Module** | Logs timestamps of user interactions |

---

## **Installation & Setup**

1. **Clone the repository**
```bash
git clone https://github.com/your-username/ethical-phishing.git
cd ethical-phishing
Create a virtual environment

bash
Copy code
python -m venv venv
Activate the virtual environment

Windows

bash
Copy code
venv\Scripts\activate
Linux / Mac

bash
Copy code
source venv/bin/activate
Install dependencies

bash
Copy code
pip install -r requirements.txt
Run the application

bash
Copy code
python app.py
Open in browser

cpp
Copy code
http://127.0.0.1:5000
Project Structure
csharp
Copy code
ethical-phishing/
├── app.py                # Main Flask app
├── phishing.db           # SQLite database
├── templates/            # Optional separate HTML templates
├── static/               # CSS, JS, images
├── screenshots/          # Screenshots for README
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
Usage
Open Home Page

Click Login Page for phishing simulation

Submit a username (safe for training)

View Awareness Page with phishing tips

Admins can visit Dashboard to check logs and analytics

Security Note
This project is for educational purposes only

No real passwords are stored

Always use a safe lab environment

Future Enhancements
Multi-stage phishing campaigns

Risk scoring system and conversion charts

Email alerts for admin

Mobile-friendly responsive design

Advanced analytics (click heatmaps, graphs)



Contact
Created by [C. ASMITHA ]
Email: kishorekishore0719@gmail.com
