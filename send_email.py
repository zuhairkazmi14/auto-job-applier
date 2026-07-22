import os
import sys
import json
import smtplib
import argparse
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

def load_env():
    """Loads environment variables specifically from the local .env file."""
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip()
    else:
        os.environ.pop("GMAIL_USER", None)
        os.environ.pop("GMAIL_APP_PASSWORD", None)



def load_config():
    """Loads JSON configuration or falls back to example config."""
    base_dir = os.path.dirname(__file__)
    config_path = os.path.join(base_dir, "config.json")
    example_path = os.path.join(base_dir, "config.example.json")
    
    target_path = config_path if os.path.exists(config_path) else example_path
    if not os.path.exists(target_path):
        print(f"Error: Configuration file not found at {target_path}")
        sys.exit(1)
        
    with open(target_path, "r", encoding="utf-8") as f:
        return json.load(f)

def log_application(job_title, company, recipient_email, status, resume_name):
    """Logs the application attempt into jobs_tracker.json."""
    tracker_path = os.path.join(os.path.dirname(__file__), "jobs_tracker.json")
    tracker = []
    
    if os.path.exists(tracker_path):
        try:
            with open(tracker_path, "r", encoding="utf-8") as f:
                tracker = json.load(f)
        except Exception:
            tracker = []

    record = {
        "id": len(tracker) + 1,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "company": company,
        "job_title": job_title,
        "contact_email": recipient_email,
        "status": status,
        "resume_attached": resume_name
    }
    
    tracker.append(record)
    with open(tracker_path, "w", encoding="utf-8") as f:
        json.dump(tracker, f, indent=2)

def send_email(recipient_email, job_title, company, resume_path, custom_subject=None, dry_run=False):
    load_env()
    config = load_config()

    sender_email = os.environ.get("GMAIL_USER") or config.get("sender_email")
    app_password = os.environ.get("GMAIL_APP_PASSWORD", "")

    if not app_password and not dry_run:
        print("Error: GMAIL_APP_PASSWORD environment variable is not set.")
        print("Please set your Gmail App Password in .env file or environment.")
        return False

    sender_name = config.get("sender_name", "Applicant")
    subject = custom_subject or config.get("default_subject", "Application for {job_title}").format(
        job_title=job_title,
        company=company,
        sender_name=sender_name
    )

    body_template = config.get("email_template", "")
    body = body_template.format(
        hiring_team=f"{company} Hiring Team" if company else "Hiring Team",
        job_title=job_title,
        company=company,
        sender_name=sender_name,
        sender_email=sender_email,
        portfolio_link=config.get("portfolio_link", ""),
        linkedin_profile=config.get("linkedin_profile", ""),
        skill_1=config.get("skill_1", "Relevant experience"),
        skill_2=config.get("skill_2", "Administrative and communication skills"),
        skill_3=config.get("skill_3", "Proficiency with relevant software tools")
    )

    resume_full_path = os.path.abspath(resume_path or config.get("default_resume_path", "resumes/resume.pdf"))
    resume_name = os.path.basename(resume_full_path) if os.path.exists(resume_full_path) else "None"

    print("==========================================")
    print(f"TO: {recipient_email}")
    print(f"FROM: {sender_email}")
    print(f"SUBJECT: {subject}")
    print(f"ATTACHMENT: {resume_full_path} ({'FOUND' if os.path.exists(resume_full_path) else 'NOT FOUND'})")
    print("------------------------------------------")
    print("BODY PREVIEW:\n" + body)
    print("==========================================")

    if dry_run:
        print("\n[DRY RUN MODE] Email was NOT sent.")
        return True

    msg = MIMEMultipart()
    msg['From'] = f"{sender_name} <{sender_email}>"
    msg['To'] = recipient_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    if os.path.exists(resume_full_path):
        with open(resume_full_path, 'rb') as f:
            part = MIMEApplication(f.read(), Name=os.path.basename(resume_full_path))
            part['Content-Disposition'] = f'attachment; filename="{os.path.basename(resume_full_path)}"'
            msg.attach(part)
    else:
        print(f"Warning: Resume file not found at {resume_full_path}. Sending without attachment.")

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()
        print(f"Success! Email sent to {recipient_email}")
        log_application(job_title, company, recipient_email, "Sent", resume_name)
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        log_application(job_title, company, recipient_email, f"Failed: {str(e)}", resume_name)
        return False

def main():
    parser = argparse.ArgumentParser(description="Auto Job Applier - Send job applications via Gmail SMTP.")
    parser.add_argument("-t", "--to", required=True, help="Recipient email address")
    parser.add_argument("-j", "--job", default="Job Position", help="Job title / role name")
    parser.add_argument("-c", "--company", default="Hiring Team", help="Company name")
    parser.add_argument("-r", "--resume", help="Path to resume PDF file")
    parser.add_argument("-s", "--subject", help="Custom email subject")
    parser.add_argument("--dry-run", action="store_true", help="Preview email without sending")

    args = parser.parse_args()

    send_email(
        recipient_email=args.to,
        job_title=args.job,
        company=args.company,
        resume_path=args.resume,
        custom_subject=args.subject,
        dry_run=args.dry_run
    )

if __name__ == "__main__":
    main()
