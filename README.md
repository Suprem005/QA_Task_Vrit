# QA_Task_Vrit


# Signup Automation – The Authorized Partner

Selenium (Python) script that automates the partner signup flow: fills the signup form,
reads the 6-digit email OTP from Gmail via IMAP, verifies it, and completes the agency,
experience, and document-upload steps.

## Prerequisites
- Python 3.14.5
- Google Chrome (Selenium 4 downloads the matching driver automatically)
- A Gmail account with 2-Step Verification and an App Password
 

## Setup
```
pip install -r requirements.txt
```
Set these environment variables (do not hardcode them):

Windows (PowerShell):
```
$env:GMAIL_LOGIN="your_address@gmail.com"
$env:GMAIL_APP_PASSWORD="apppassword_without_spaces"
```

## How to run
```
python signup_automation_script.py
```

## What the script does
1. Opens the site and starts signup using a unique email
2. Reads the OTP from the Gmail inbox using `imaplib`.
3. Completes agency details, region selection, experience level, and file uploads.
4. Submits the form.

## Test data
- Name: Suprem Shrestha (test data)
- Email: stha.zuprem@gmail.com
- Password: 123456789!A
- Phone: random 10 digit
- Uploaded file: `dummy file/ErSuprem_Shrestha_resume(updated).pdf`

## Environment
- Language: Python [3.14.5]
- Framework: Selenium [4.55.0]
- Browser: Chrome [159.0.8154.108 (Official Build) (64-bit) (cohort: Stable) ]
- OS: Windows [11]

## Notes / known limitations
- The site rate-limits signup (HTTP 429); avoid running the script many times in a row.
- Gmail OTP is read through IMAP with an App Password because Google blocks automated browser logins.

## Deliverables
- `signup_automation_script.py`
- `test_report.pdf`
- `demo_video.mp4`