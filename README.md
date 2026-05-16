# ScholarShield AI 🛡️

A Python + Streamlit mini project that checks the scam risk of scholarship, internship, and job opportunity posts.

## Real-Life Problem

Students often see scholarship, internship, and job offers on Facebook, WhatsApp, Telegram, and random websites.

Many fake posts use tricks like:
- "Pay registration fee first"
- "Guaranteed visa"
- "No IELTS needed"
- "Send NID/passport copy"
- "WhatsApp only"
- "Apply within 24 hours"

**ScholarShield AI** helps students identify red flags before they share documents or send money.

## Features

- Paste any scholarship, internship, or job post
- Get a risk score from 0 to 100
- Shows risk level: Low, Medium, or High
- Detects red flags such as payment request, urgency, guaranteed result, sensitive data request, and unofficial contact channel
- Gives safe actions to verify the opportunity
- Supports batch checking with CSV upload
- No paid API needed

## Tech Stack

- Python
- Streamlit
- Pandas
- Rule-based NLP
- Regex keyword matching

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

If Streamlit is not recognized on Windows:

```bash
python -m streamlit run app.py
```

## Project Structure

```text
scholarshield-ai/
│
├── app.py
├── scam_detector.py
├── sample_posts.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Example Input

```text
Congratulations! You are selected for a fully funded Canada scholarship.
Pay only 2500 BDT registration fee today through bKash to confirm your seat.
Send your NID, passport copy, and bank information.
Limited seats. No IELTS needed. Guaranteed visa.
```

## Example Output

```text
Risk Score: 100/100
Risk Level: High Risk

Red Flags:
- Asking for money or processing/registration fee
- Creating urgency or pressure to act fast
- Promising guaranteed scholarship, job, or visa
- Requesting sensitive personal or financial information
```

## Important Note

This project is an educational risk-checking tool. It does not guarantee that a post is real or fake. Users should always verify from official sources.

## Future Improvements

- Add Bangla language scam keyword support
- Add link/domain verification
- Add screenshot OCR support
- Add ML model trained on scam/fraud text
- Add browser extension version

## LinkedIn Post Caption

I built a mini project called **ScholarShield AI** 🛡️

It solves a real problem for students: fake scholarship, internship, and job opportunity posts.

Many students see posts that ask for registration fees, personal documents, or urgent payment. ScholarShield AI helps users check the scam-risk level before sharing documents or sending money.

What it does:
- Analyzes scholarship/internship/job posts
- Detects scam-like red flags
- Gives a risk score from 0 to 100
- Shows Low, Medium, or High Risk
- Suggests safe verification actions
- Supports CSV batch checking

Tech used:
- Python
- Streamlit
- Pandas
- Regex
- Rule-based NLP

No paid API was used.

This is part of my learning journey in AI/ML and real-world problem-solving with Python.

#Python #AI #MachineLearning #Streamlit #StudentProjects #CyberSafety #LearningByBuilding
