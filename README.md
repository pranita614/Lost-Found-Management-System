🌐 Lost & Found Management System
A Smart Web Platform to Report, Find & Recover Lost Items

Building a secure, user-friendly Lost & Found web application that helps people reconnect with their belongings.
Developed using Django, HTML/CSS, JavaScript, and SQLite, with clean UI and email verification for secure user access.

✨ Key Features
🔍 Search & Recover
1.Browse all found items
2.Smart keyword search
3.Clear item details + image previews

📢 Report Items
1.Report lost or found items with images
2.Simple, intuitive submission forms
3.Auto-timestamp for accurate record keeping

🔐 Secure User Accounts
1.Login & Registration system
2.Email verification using SMTP
3.Password validation & secure hashing

📩 Contact Form
1.Users can send inquiries
2.Messages delivered via email
3.Confirmation success alerts

🖼️ Clean, Modern UI
1.Fully responsive design
2.Smooth navigation
3.Minimalistic dark/light layouts

🛠️ Tech Stack
Layer	              Technologies
Frontend          	HTML, CSS, JavaScript
Backend	            Django
Database	          SQLite
Email Service	      Gmail SMTP
Version Control	    Git & GitHub

UI Preview:
🔐 Login Page  
<img alt="Login_Page" src="https://github.com/user-attachments/assets/55169a3a-6c5d-4583-850e-d0bf0aa5a289" />
🏠 Home Page
<img alt="Home_Page" src="https://github.com/user-attachments/assets/52c0c2ba-7f1c-4714-920d-a2c1ca5ec900" />
📝 Report Item Page
<img alt="Reporting_Page" src="https://github.com/user-attachments/assets/f9bd0838-2415-4574-a718-d4ee40761b1c" />
📞 Contact Page 
<img alt="Contact Details_Page" src="https://github.com/user-attachments/assets/a72b8441-3e56-4619-a91a-7440f1547658" />


🚀 How to Run the Project
# Clone repo
git clone <your_repo_url>
cd LostAndFound

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver


