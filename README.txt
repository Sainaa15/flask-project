FLASK REGISTRATION SITE

How to run in VS Code:

1. Extract the zip file.
2. Open the extracted folder in VS Code.
3. Open Terminal in VS Code.
4. Install packages:
   pip install -r requirements.txt
5. Run:
   python app.py
6. Open registration page:
   http://127.0.0.1:5000/register
7. Open admin page:
   http://127.0.0.1:5000/admin
8. Download Excel from admin page by clicking "Download Excel".

How to share to users on the same Wi-Fi network:

1. Run the app:
   python app.py
2. Find your computer IPv4 address:
   Windows: open CMD and type ipconfig
3. Give users this link, replacing YOUR-IP with your IPv4 address:
   http://YOUR-IP:5000/register

Example:
   http://192.168.1.25:5000/register

Important:
- Your computer and users must be on the same Wi-Fi/network.
- Keep the Flask terminal open while users register.
- If Windows Firewall asks permission, allow Python/Flask.

Admin link:
   http://YOUR-IP:5000/admin

Note:
This simple version has no admin password. Do not share the admin link publicly.
