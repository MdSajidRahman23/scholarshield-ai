import re
from dataclasses import dataclass
from typing import List, Dict


@dataclass
class RiskResult:
    score: int
    level: str
    red_flags: List[str]
    safe_actions: List[str]


RISK_RULES = [
    {
        "name": "Money request",
        "keywords": ["fee", "payment", "pay", "bkash", "nagad", "rocket", "processing fee", "registration fee", "send money"],
        "points": 25,
        "flag": "Asking for money or processing/registration fee"
    },
    {
        "name": "Urgency pressure",
        "keywords": ["urgent", "today", "within 24 hours", "limited seats", "last chance", "immediately", "hurry"],
        "points": 15,
        "flag": "Creating urgency or pressure to act fast"
    },
    {
        "name": "Guaranteed result",
        "keywords": ["guaranteed visa", "100% guaranteed", "guaranteed job", "selected", "confirmed seat", "no rejection"],
        "points": 20,
        "flag": "Promising guaranteed scholarship, job, or visa"
    },
    {
        "name": "Sensitive information request",
        "keywords": ["nid", "passport copy", "bank information", "bank account", "otp", "password", "pin", "card number"],
        "points": 25,
        "flag": "Requesting sensitive personal or financial information"
    },
    {
        "name": "Unofficial contact channel",
        "keywords": ["whatsapp only", "telegram", "inbox me", "dm me", "personal number", "imo"],
        "points": 15,
        "flag": "Using unofficial or private contact channels"
    },
    {
        "name": "Too good to be true",
        "keywords": ["no ielts", "no experience", "free visa", "easy money", "earn daily", "work 1 hour"],
        "points": 15,
        "flag": "Offer sounds too good to be true"
    },
    {
        "name": "No official process",
        "keywords": ["no interview", "no exam", "direct selection", "without documents", "instant approval"],
        "points": 15,
        "flag": "Skipping normal selection or verification process"
    }
]


SAFE_SIGNALS = [
    {
        "keywords": ["official portal", "university portal", "gov.bd", "edu", "official website"],
        "points": -15,
        "signal": "Mentions an official portal or institution website"
    },
    {
        "keywords": ["no application fee", "no fee", "free application"],
        "points": -10,
        "signal": "Clearly says no fee is required"
    },
    {
        "keywords": ["cv", "transcript", "statement of purpose", "deadline", "eligibility"],
        "points": -5,
        "signal": "Mentions normal academic/application documents"
    }
]


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def find_matches(text: str, keywords: List[str]) -> List[str]:
    found = []
    for keyword in keywords:
        pattern = r"\b" + re.escape(keyword.lower()) + r"\b"
        if re.search(pattern, text):
            found.append(keyword)
    return found


def calculate_risk(text: str) -> RiskResult:
    cleaned = clean_text(text)
    score = 0
    red_flags = []
    safe_signals = []

    for rule in RISK_RULES:
        matches = find_matches(cleaned, rule["keywords"])
        if matches:
            score += rule["points"]
            red_flags.append(f"{rule['flag']} — matched: {', '.join(matches)}")

    for signal in SAFE_SIGNALS:
        matches = find_matches(cleaned, signal["keywords"])
        if matches:
            score += signal["points"]
            safe_signals.append(f"{signal['signal']} — matched: {', '.join(matches)}")

    score = max(0, min(100, score))

    if score >= 70:
        level = "High Risk"
    elif score >= 35:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    safe_actions = generate_safe_actions(level, red_flags, safe_signals)

    return RiskResult(
        score=score,
        level=level,
        red_flags=red_flags if red_flags else ["No major red flags detected by the rule engine."],
        safe_actions=safe_actions
    )


def generate_safe_actions(level: str, red_flags: List[str], safe_signals: List[str]) -> List[str]:
    actions = [
        "Verify the organization through its official website.",
        "Search for the opportunity title with words like 'scam', 'review', or 'fraud'.",
        "Do not send money before checking official sources.",
        "Do not share OTP, password, PIN, bank details, NID, or passport copy with unknown people."
    ]

    if level == "High Risk":
        actions.insert(0, "Do not apply or pay until the source is verified.")
        actions.append("Report the post/account if it is clearly fraudulent.")
    elif level == "Medium Risk":
        actions.insert(0, "Proceed carefully and verify all details before applying.")
    else:
        actions.insert(0, "Risk seems lower, but still verify the source before sharing documents.")

    if safe_signals:
        actions.append("Some safe signals were found, but they do not guarantee that the opportunity is real.")

    return actions


def explain_score(result: RiskResult) -> str:
    if result.level == "High Risk":
        return "This post contains multiple scam-like signals. The user should avoid payment and verify the source first."
    if result.level == "Medium Risk":
        return "This post has some warning signs. The user should verify carefully before applying."
    return "This post has fewer warning signs, but manual verification is still recommended."
