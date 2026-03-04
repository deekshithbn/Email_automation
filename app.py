<<<<<<< HEAD
import os
import csv
import smtplib
import re
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

# Gmail Credentials (from send_mail.py)
SENDER_EMAIL = "deekshithbn892@gmail.com"
PASSWORD = "tsbn zsye jzqu grro"

EMAIL_SUBJECT = "Welcome to GrowWell"
EMAIL_BODY = """Hello,
Thank you for contacting GrowWell Groups.
We will get back to you soon.
"""

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def parse_csv(file_path):
    emails = set()
    try:
        with open(file_path, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                for item in row:
                    item = item.strip()
                    if is_valid_email(item):
                        emails.add(item)
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
    return emails

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/parse-emails', methods=['POST'])
def parse_emails():
    email_list = set()
    
    # 1. Manual entry
    manual_emails = request.form.get('manual_emails', '')
    if manual_emails:
        entries = re.split(r'[,\n\s]+', manual_emails)
        for entry in entries:
            entry = entry.strip()
            if is_valid_email(entry):
                email_list.add(entry)

    # 2. File upload
    if 'csv_file' in request.files:
        file = request.files['csv_file']
        if file and file.filename.endswith('.csv'):
            filename = secure_filename(file.filename)
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(path)
            email_list.update(parse_csv(path))

    # 3. Folder upload (handled via multiple files entry)
    if 'folder_files' in request.files:
        files = request.files.getlist('folder_files')
        for file in files:
            if file and file.filename.endswith('.csv'):
                filename = secure_filename(file.filename)
                path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(path)
                email_list.update(parse_csv(path))

    return jsonify({"emails": list(email_list), "count": len(email_list)})

@app.route('/send-mails', methods=['POST'])
def send_mails():
    data = request.json
    emails = data.get('emails', [])
    
    if not emails:
        return jsonify({"success": False, "message": "No emails provided"}), 400

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, PASSWORD)
        
        message = f"Subject: {EMAIL_SUBJECT}\n\n{EMAIL_BODY}"
        
        for email in emails:
            server.sendmail(SENDER_EMAIL, email, message)
        
        server.quit()
        return jsonify({"success": True, "message": f"Successfully sent to {len(emails)} emails!"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == '__main__':
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
    app.run(debug=True)
=======
import os
import csv
import smtplib
import re
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

# Gmail Credentials (from send_mail.py)
SENDER_EMAIL = "deekshithbn892@gmail.com"
PASSWORD = "tsbn zsye jzqu grro"

EMAIL_SUBJECT = "Welcome to GrowWell"
EMAIL_BODY = """Hello,
Thank you for contacting GrowWell Groups.
We will get back to you soon.
"""

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def parse_csv(file_path):
    emails = set()
    try:
        with open(file_path, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                for item in row:
                    item = item.strip()
                    if is_valid_email(item):
                        emails.add(item)
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
    return emails

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/parse-emails', methods=['POST'])
def parse_emails():
    email_list = set()
    
    # 1. Manual entry
    manual_emails = request.form.get('manual_emails', '')
    if manual_emails:
        entries = re.split(r'[,\n\s]+', manual_emails)
        for entry in entries:
            entry = entry.strip()
            if is_valid_email(entry):
                email_list.add(entry)

    # 2. File upload
    if 'csv_file' in request.files:
        file = request.files['csv_file']
        if file and file.filename.endswith('.csv'):
            filename = secure_filename(file.filename)
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(path)
            email_list.update(parse_csv(path))

    # 3. Folder upload (handled via multiple files entry)
    if 'folder_files' in request.files:
        files = request.files.getlist('folder_files')
        for file in files:
            if file and file.filename.endswith('.csv'):
                filename = secure_filename(file.filename)
                path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(path)
                email_list.update(parse_csv(path))

    return jsonify({"emails": list(email_list), "count": len(email_list)})

@app.route('/send-mails', methods=['POST'])
def send_mails():
    data = request.json
    emails = data.get('emails', [])
    
    if not emails:
        return jsonify({"success": False, "message": "No emails provided"}), 400

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, PASSWORD)
        
        message = f"Subject: {EMAIL_SUBJECT}\n\n{EMAIL_BODY}"
        
        for email in emails:
            server.sendmail(SENDER_EMAIL, email, message)
        
        server.quit()
        return jsonify({"success": True, "message": f"Successfully sent to {len(emails)} emails!"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == '__main__':
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
    app.run(debug=True)
>>>>>>> 320d8823ff9b45d8c1cfa82b617d8d420f60e0e8
