# 🚀 Auto Job Applier

A lightweight, customizable Python tool to automate job application emails via Gmail SMTP, attach resumes, and track job applications in a JSON log.

---

## ✨ Features

- **Automated Emailing**: Sends personalized application emails directly using Gmail SMTP.
- **Dynamic Configuration**: Customize user profiles, skills, portfolio links, and email templates using `config.json`.
- **Application Tracker**: Automatically logs sent applications (date, company, position, recipient, status) into `jobs_tracker.json`.
- **Dry-Run Mode**: Preview your formatted email and attachment details in the console before actually sending anything.
- **Privacy & Security**: Native `.gitignore` protection ensures `.env` credentials and personal `.pdf` resumes are never accidentally pushed to GitHub.

---

## 📁 Repository Structure

```text
auto-job-applier/
├── send_email.py         # Main CLI application runner
├── config.example.json   # Template profile & email layout
├── .env.example          # Template environment credentials file
├── jobs_tracker.json     # Clean application history log
├── requirements.txt      # Python dependencies
├── .gitignore            # Git exclusion rules for privacy & security
└── resumes/
    └── README.md         # Instructions for placing PDF resumes
```

---

## 🛠️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/auto-job-applier.git
cd auto-job-applier
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Credentials (`.env`)

1. Copy `.env.example` to create your own `.env` file:

```bash
cp .env.example .env
```

2. Open `.env` and fill in your Gmail address and **Gmail App Password**:

```env
GMAIL_USER=your_email@gmail.com
GMAIL_APP_PASSWORD=abcd1234efgh5678
```

> **🔑 How to get a Gmail App Password:**
> 1. Enable 2-Step Verification on your Google Account ([myaccount.google.com/security](https://myaccount.google.com/security)).
> 2. Search for **App Passwords** or navigate to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
> 3. Generate a new App Password (select App: *Mail*, Device: *Other*).
> 4. Copy the generated 16-character code into your `.env` file.

### 4. Setup Profile & Template (`config.json`)

Copy `config.example.json` to `config.json` and customize your information:

```bash
cp config.example.json config.json
```

---

## 🚀 Usage

### 🔍 Dry Run (Preview Email Without Sending)

Verify your email content and attachment paths without sending an actual email:

```bash
python send_email.py -t hiring@company.com -j "Software Engineer" -c "TechCorp" --dry-run
```

### 📤 Send a Live Application Email

```bash
python send_email.py -t hiring@company.com -j "Virtual Assistant" -c "Acme Inc"
```

### 📄 Specify a Custom Resume PDF

```bash
python send_email.py -t hiring@company.com -j "Social Media Manager" -c "Media Co" -r "resumes/my_custom_resume.pdf"
```

---

## 📊 Application Tracking

Every sent email attempt automatically appends a record to `jobs_tracker.json`:

```json
[
  {
    "id": 1,
    "date": "2026-07-23 02:15:00",
    "company": "Acme Inc",
    "job_title": "Virtual Assistant",
    "contact_email": "hiring@company.com",
    "status": "Sent",
    "resume_attached": "resume.pdf"
  }
]
```

---

## 🛡️ Security & Privacy Notice

- **Never commit your `.env` or `config.json` files.**
- This repository is configured with `.gitignore` to block `.env`, custom `config.json`, and PDF files from being tracked by Git.
- Always test using `--dry-run` first!

---

## 📄 License

MIT License. Free to use, modify, and distribute.
