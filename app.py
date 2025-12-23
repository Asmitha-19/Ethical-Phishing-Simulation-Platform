from flask import Flask, request, redirect, render_template_string
import sqlite3
import datetime

app = Flask(__name__)

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("phishing.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stage TEXT,
            username TEXT,
            ip TEXT,
            time TEXT
        )
    """)
    conn.commit()
    conn.close()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Ethical Phishing Simulation</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body {
    margin:0;
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background: linear-gradient(135deg,#667eea,#764ba2);
    font-family: 'Poppins', sans-serif;
    color:white;
}
.card {
    background: rgba(255,255,255,0.1);
    padding: 40px;
    border-radius: 20px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.3);
    text-align:center;
    max-width:500px;
}
.card h1 {
    margin-bottom: 20px;
    font-weight: 600;
}
.card a {
    display:block;
    margin:15px auto;
    padding:12px 25px;
    width:80%;
    max-width:300px;
    border-radius:8px;
    font-weight:bold;
    text-decoration:none;
    text-align:center;
    transition: 0.3s;
}
.login-btn {
    background: #ffffff;
    color:#333;
}
.login-btn:hover {
    opacity:0.9;
}
.dashboard-btn {
    background: #00ff88;
    color:#000;
}
.dashboard-btn:hover {
    opacity:0.9;
}
</style>
</head>
<body>

<div class="card">
    <h1>Ethical Phishing Simulation</h1>
    <p>Train yourself to detect phishing attacks in a safe environment</p>
    <a href="/login" class="login-btn btn">Open Login Page</a>
    <a href="/dashboard" class="dashboard-btn btn">Admin Dashboard</a>
</div>

</body>
</html>
""")

# ---------------- FAKE LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        ip = request.remote_addr
        time = str(datetime.datetime.now())

        conn = sqlite3.connect("phishing.db")
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO logs (stage, username, ip, time) VALUES (?,?,?,?)",
            ("credentials_entered", username, ip, time)
        )
        conn.commit()
        conn.close()

        return redirect("/awareness")

    # ✅ THIS RETURN MUST BE INSIDE login()
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Secure Login</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
<style>
body{
    margin:0;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:linear-gradient(135deg,#667eea,#764ba2);
    font-family:'Poppins',sans-serif;
}
.card{
    background:white;
    width:380px;
    padding:35px;
    border-radius:15px;
    box-shadow:0 20px 40px rgba(0,0,0,0.3);
    text-align:center;
}
.card h2{
    margin-bottom:5px;
    color:#333;
}
.card p{
    color:#777;
    font-size:14px;
    margin-bottom:25px;
}
input{
    width:100%;
    padding:12px;
    margin:10px 0;
    border-radius:8px;
    border:1px solid #ccc;
    font-size:14px;
}
button{
    width:100%;
    padding:12px;
    margin-top:15px;
    border:none;
    border-radius:8px;
    background:linear-gradient(to right,#667eea,#764ba2);
    color:white;
    font-size:16px;
    cursor:pointer;
}
button:hover{
    opacity:0.9;
}
.footer{
    margin-top:20px;
    font-size:12px;
    color:#aaa;
}
</style>
</head>
<body>

<div class="card">
    <h2>Secure Portal</h2>
    <p>Sign in to continue</p>
    <form method="post">
        <input type="text" name="username" placeholder="Email or Username" required>
        <input type="password" placeholder="Password" required>
        <button type="submit">Login</button>
    </form>
    <div class="footer">
        Protected by Ethical Security
    </div>
</div>

</body>
</html>
""")

# ---------------- AWARENESS ----------------
@app.route("/awareness")
def awareness():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Awareness Page</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body {
    margin:0;
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background: linear-gradient(135deg,#667eea,#764ba2);
    font-family: 'Poppins', sans-serif;
    color:white;
}
.card {
    background: rgba(255,255,255,0.1);
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    max-width:500px;
    text-align:center;
}
.card h2 {
    margin-bottom: 15px;
    font-weight: 600;
}
.card ul {
    text-align:left;
    margin: 20px 0;
    padding-left: 20px;
}
.card ul li {
    margin-bottom: 10px;
    font-size:16px;
}
.btn-home {
    background: #00ff88;
    color: black;
    font-weight: bold;
    padding:10px 20px;
    border-radius:8px;
    text-decoration:none;
    display:inline-block;
    margin-top:20px;
}
.btn-home:hover {
    opacity:0.9;
}
</style>
</head>
<body>

<div class="card">
    <h2>Phishing Awareness</h2>
    <p>Congratulations! You have completed the phishing simulation.</p>
    <ul>
        <li>✅ Do not click unknown links or emails from unknown senders.</li>
        <li>✅ Always verify sender email addresses before entering credentials.</li>
        <li>✅ Never share passwords or sensitive information online.</li>
        <li>✅ Use two-factor authentication whenever possible.</li>
        <li>✅ Report suspicious emails to your IT/security team.</li>
    </ul>
    <a href="/" class="btn-home">Back to Home</a>
</div>

</body>
</html>
""")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect("phishing.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM logs ORDER BY time DESC")
    rows = cur.fetchall()
    conn.close()

    total_clicks = len(rows)
    creds_submitted = len([r for r in rows if r[1]=="credentials_entered"])
    
    # Build recent activity HTML
    recent_html = ""
    for r in rows[:10]:  # Show last 10 entries
        recent_html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>"

    return render_template_string(f"""
<!DOCTYPE html>
<html>
<head>
<title>Admin Dashboard</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body {{
    background: linear-gradient(135deg,#667eea,#764ba2);
    font-family: 'Poppins', sans-serif;
    color: white;
}}
.card {{
    background: rgba(255,255,255,0.1);
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 20px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.3);
}}
h1, h3 {{ color: #fff; }}
.table th {{
    background: rgba(255,255,255,0.3);
    color: white;
}}
.table-striped tbody tr:nth-of-type(odd) {{
    background-color: rgba(255,255,255,0.1);
}}
.table-striped tbody tr:nth-of-type(even) {{
    background-color: rgba(255,255,255,0.2);
}}
.btn-home {{
    background: #00ff88;
    color: black;
    font-weight: bold;
}}
</style>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body class="p-4">
<div class="container-fluid">
<h1 class="mb-4">Admin Dashboard</h1>

<div class="row mb-4">
<div class="col-md-3">
<div class="card text-center">
<h3>Total Clicks</h3>
<h2>{total_clicks}</h2>
</div></div>
<div class="col-md-3">
<div class="card text-center">
<h3>Creds Submitted</h3>
<h2>{creds_submitted}</h2>
</div></div>
<div class="col-md-3">
<div class="card text-center">
<h3>Conversion Rate</h3>
<h2>{round((creds_submitted/total_clicks)*100,1) if total_clicks else 0}%</h2>
</div></div>
</div>

<div class="row">
<div class="col-md-8">
<div class="card">
<h3>Recent Activity</h3>
<table class="table table-striped text-white">
<thead>
<tr><th>ID</th><th>Stage</th><th>Username</th><th>Time</th></tr>
</thead>
<tbody>
{recent_html}
</tbody>
</table>
</div></div>
<div class="col-md-4">
<div class="card text-center">
<h3>Quick Actions</h3>
<a href="/" class="btn btn-home mt-3 w-100">Go Home</a>
</div></div>
</div>
</div>
</body>
</html>
""")

# ---------------- RUN ----------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
