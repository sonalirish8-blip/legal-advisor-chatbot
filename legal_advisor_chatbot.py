# ============================================================
# LEGAL DOCUMENT SIMPLIFICATION & RIGHTS ADVISOR CHATBOT
# Project #38 | IntersElite AI & ML with Python Program
# ============================================================
# Run this in Google Colab or locally with Python 3.8+
# Install dependencies: pip install scikit-learn pandas numpy nltk transformers

# ─────────────────────────────────────────────────────────────
# SECTION 1: INSTALL & IMPORT DEPENDENCIES
# ─────────────────────────────────────────────────────────────

# !pip install scikit-learn pandas numpy nltk

import re
import random
import textwrap
from datetime import datetime

# ─────────────────────────────────────────────────────────────
# SECTION 2: KNOWLEDGE BASE — Legal Rights & Schemes
# ─────────────────────────────────────────────────────────────

LEGAL_KNOWLEDGE_BASE = {
    "tenant_rights": {
        "keywords": ["rent", "tenant", "landlord", "eviction", "lease", "rental", "deposit", "notice"],
        "answer": (
            "📋 TENANT RIGHTS IN INDIA:\n"
            "• Landlord CANNOT evict you without a valid written notice (minimum 15–30 days depending on state).\n"
            "• Security deposit is typically 1–3 months' rent and must be returned within 30 days of vacating.\n"
            "• Rent cannot be increased arbitrarily mid-lease without written agreement.\n"
            "• You have the right to a habitable property with functional water, electricity, and sanitation.\n"
            "• Any eviction must follow proper legal channels — self-help eviction (changing locks, removing belongings) is ILLEGAL.\n"
            "⚠️ Red Flags in Lease: Watch for clauses allowing entry without notice, one-sided penalty clauses, or waiving your right to dispute."
        )
    },
    "employment_rights": {
        "keywords": ["salary", "fired", "job", "employment", "workplace", "employer", "labour", "PF", "ESI", "leave", "dismissed", "resign"],
        "answer": (
            "💼 EMPLOYMENT RIGHTS IN INDIA:\n"
            "• PF (Provident Fund): Mandatory for companies with 20+ employees. Employer contributes 12% of basic salary.\n"
            "• Gratuity: Payable after 5 years of continuous service — 15 days salary × years of service.\n"
            "• Notice Period: As per contract, typically 1–3 months. Waivable by paying equivalent salary.\n"
            "• Wrongful Termination: If fired without valid reason, you can file a complaint with the Labour Commissioner.\n"
            "• Earned Leave: Minimum 1 day for every 20 days worked (Factories Act). Unused leave can be encashed.\n"
            "• Sexual Harassment at Workplace: File a complaint with Internal Complaints Committee (POSH Act, 2013)."
        )
    },
    "consumer_rights": {
        "keywords": ["product", "defective", "refund", "consumer", "cheated", "fraud", "service", "complaint", "purchase", "online"],
        "answer": (
            "🛒 CONSUMER RIGHTS IN INDIA (Consumer Protection Act, 2019):\n"
            "• Right to Refund: For defective products or deficient services within warranty period.\n"
            "• Where to Complain:\n"
            "   - District Forum: Claims up to ₹1 crore\n"
            "   - State Commission: Claims ₹1 crore – ₹10 crore\n"
            "   - National Commission: Claims above ₹10 crore\n"
            "• National Consumer Helpline: 1800-11-4000 (Toll-free)\n"
            "• Online Complaint: consumerhelpline.gov.in\n"
            "• E-Commerce: Platform must resolve complaints within 48 hours under new rules."
        )
    },
    "pm_kisan": {
        "keywords": ["kisan", "farmer", "agriculture", "farming", "pm-kisan", "subsidy", "crop"],
        "answer": (
            "🌾 PM-KISAN SCHEME ELIGIBILITY:\n"
            "• All landholder farmer families across India.\n"
            "• Benefit: ₹6,000 per year in 3 equal installments of ₹2,000 each.\n"
            "• NOT eligible: Institutional landholders, government employees, income tax payers, professionals.\n"
            "• How to Apply: Visit nearest Common Service Centre (CSC) or apply at pmkisan.gov.in.\n"
            "• Documents needed: Aadhaar card, land records (Khatoni), bank account details."
        )
    },
    "ayushman_bharat": {
        "keywords": ["health", "hospital", "medical", "ayushman", "insurance", "treatment", "ration card"],
        "answer": (
            "🏥 AYUSHMAN BHARAT (PM-JAY) ELIGIBILITY:\n"
            "• Benefit: Up to ₹5 lakh per family per year for secondary & tertiary hospitalisation.\n"
            "• Who is eligible: Families listed in SECC 2011 database (Socio-Economic Caste Census).\n"
            "• Check eligibility: pmjay.gov.in or call 14555 / 1800-111-565 (Toll-free).\n"
            "• No premium payment required by beneficiary.\n"
            "• Over 24,000 empanelled hospitals across India accept this scheme."
        )
    },
    "nda": {
        "keywords": ["NDA", "non-disclosure", "confidential", "agreement", "contract", "sign"],
        "answer": (
            "📄 NDA (Non-Disclosure Agreement) — KEY CLAUSES TO CHECK:\n"
            "• Definition of Confidential Information: Should be specific, not overly broad.\n"
            "• Duration: Typically 2–5 years. Perpetual NDAs should be questioned.\n"
            "• Permitted Disclosures: Ensure exceptions for legally compelled disclosure exist.\n"
            "• Mutual vs. One-Way: Mutual NDA protects both parties equally.\n"
            "• Remedies Clause: 'Injunctive relief' is standard but watch for excessive penalty clauses.\n"
            "⚠️ Red Flags: Clauses that prevent you from working in the same industry, indefinite duration, and unclear scope of 'confidential information'."
        )
    },
    "gst": {
        "keywords": ["GST", "tax", "business", "GSTIN", "invoice", "filing", "return"],
        "answer": (
            "🧾 GST BASICS FOR SMALL BUSINESSES:\n"
            "• Registration mandatory if annual turnover > ₹40 lakh (goods) or ₹20 lakh (services).\n"
            "• Key Returns: GSTR-1 (sales, monthly/quarterly), GSTR-3B (monthly summary), GSTR-9 (annual).\n"
            "• Penalty for late filing: ₹50/day (₹20/day for nil returns), max ₹10,000.\n"
            "• Input Tax Credit (ITC): You can claim credit for GST paid on business purchases.\n"
            "• E-Invoice: Mandatory for businesses with turnover > ₹5 crore from 2023.\n"
            "• GST Helpline: 1800-103-4786"
        )
    },
    "mgnrega": {
        "keywords": ["MGNREGA", "rural", "work", "wage", "job card", "100 days"],
        "answer": (
            "🔨 MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act):\n"
            "• Guarantees 100 days of paid employment per year to rural households.\n"
            "• Wages are paid directly to bank/post office accounts within 15 days.\n"
            "• If work is not provided within 15 days of application, you are entitled to unemployment allowance.\n"
            "• How to Apply: Contact your local Gram Panchayat with Aadhaar & Job Card.\n"
            "• Complaint: File at ombudsperson at the district level or nreganarep.nic.in."
        )
    },
    "general_rights": {
        "keywords": ["rights", "help", "advice", "legal", "law", "what can i do", "lawyer"],
        "answer": (
            "⚖️ GENERAL LEGAL RESOURCES IN INDIA:\n"
            "• National Legal Services Authority (NALSA): Free legal aid — nalsa.gov.in | Helpline: 15100\n"
            "• District Legal Services Authority (DLSA): Free lawyers for those who cannot afford one.\n"
            "• Lok Adalat: Fast, out-of-court settlements for civil disputes.\n"
            "• RTI (Right to Information): File at rtionline.gov.in to get information from any government office.\n"
            "• Police Complaint: File FIR at nearest police station or at cybercrime.gov.in for online fraud.\n"
            "• Women Helpline: 181 | Child Helpline: 1098 | Senior Citizen Helpline: 14567"
        )
    }
}

# ─────────────────────────────────────────────────────────────
# SECTION 3: DOCUMENT SIMPLIFIER
# ─────────────────────────────────────────────────────────────

LEGAL_JARGON = {
    "hereinafter": "from now on called",
    "whereas": "given that",
    "notwithstanding": "despite",
    "indemnify": "protect from loss or legal claims",
    "pursuant to": "according to",
    "inter alia": "among other things",
    "force majeure": "unforeseeable events (like disasters or wars)",
    "bona fide": "genuine / in good faith",
    "ab initio": "from the beginning",
    "ipso facto": "by that very fact",
    "per se": "by itself",
    "prima facie": "at first look / on the surface",
    "lien": "legal right to hold someone's property until a debt is paid",
    "arbitration": "resolving disputes outside of court through a neutral third party",
    "liquidated damages": "pre-agreed penalty amount for contract breach",
    "subrogation": "one party taking over another's legal rights",
    "encumbrance": "a claim or lien on property",
    "covenant": "a legally binding promise",
    "jurisdiction": "the legal authority or region where a law applies",
    "indemnification": "compensation for harm or loss",
}

RED_FLAGS = [
    ("unilateral", "⚠️ RED FLAG: One party can change terms without your consent."),
    ("sole discretion", "⚠️ RED FLAG: Other party has unlimited decision-making power."),
    ("waive", "⚠️ RED FLAG: You may be giving up an important legal right."),
    ("irrevocable", "⚠️ RED FLAG: This cannot be undone — think carefully before signing."),
    ("perpetual", "⚠️ RED FLAG: This obligation has no end date."),
    ("indemnify and hold harmless", "⚠️ RED FLAG: You take on ALL liability — even for others' mistakes."),
    ("automatic renewal", "⚠️ RED FLAG: Contract renews without explicit action — set a reminder to review."),
    ("non-compete", "⚠️ RED FLAG: May restrict your ability to work in your field after leaving."),
]

def simplify_document(text):
    """Replace legal jargon with plain language and flag red flags."""
    simplified = text
    flags_found = []

    # Replace jargon
    for term, plain in LEGAL_JARGON.items():
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        simplified = pattern.sub(f"{plain} [was: '{term}']", simplified)

    # Find red flags
    for trigger, warning in RED_FLAGS:
        if trigger.lower() in text.lower():
            flags_found.append(warning)

    return simplified, flags_found

# ─────────────────────────────────────────────────────────────
# SECTION 4: CHATBOT ENGINE
# ─────────────────────────────────────────────────────────────

def get_response(user_input):
    """Match user query to the best knowledge base entry."""
    user_lower = user_input.lower()

    # Document simplification mode
    if len(user_input) > 200:
        simplified, flags = simplify_document(user_input)
        response = "📝 SIMPLIFIED VERSION:\n\n" + simplified[:1500]
        if flags:
            response += "\n\n" + "\n".join(flags)
        else:
            response += "\n\n✅ No major red flags detected in the pasted section."
        return response

    # Knowledge base matching
    best_match = None
    best_score = 0

    for topic, data in LEGAL_KNOWLEDGE_BASE.items():
        score = sum(1 for kw in data["keywords"] if kw.lower() in user_lower)
        if score > best_score:
            best_score = score
            best_match = data["answer"]

    if best_match and best_score > 0:
        return best_match

    # Fallback
    return (
        "I'm not sure about that specific topic. Here are things I can help with:\n"
        "• 🏠 Tenant & Rental Rights\n"
        "• 💼 Employee & Labour Rights\n"
        "• 🛒 Consumer Rights & Complaints\n"
        "• 🌾 PM-Kisan & Farmer Schemes\n"
        "• 🏥 Ayushman Bharat Health Scheme\n"
        "• 📄 NDA / Contract Review\n"
        "• 🧾 GST for Small Businesses\n"
        "• 🔨 MGNREGA Employment Scheme\n"
        "• 📋 Paste any legal document text (200+ chars) for plain-language simplification!\n\n"
        "Type your question or paste a legal clause to get started."
    )

# ─────────────────────────────────────────────────────────────
# SECTION 5: DEMO — Automated Test Run
# ─────────────────────────────────────────────────────────────

def run_demo():
    demo_queries = [
        "My landlord is threatening to evict me without notice. What are my rights?",
        "Am I eligible for Ayushman Bharat health insurance?",
        "My employer hasn't paid my PF. What can I do?",
        "I bought a defective product online. How do I get a refund?",
        "Tell me about MGNREGA scheme for rural workers.",
        (
            "The Employee hereby agrees to indemnify and hold harmless the Employer "
            "from any claims arising notwithstanding the nature of the employment, "
            "with irrevocable effect, pursuant to the terms hereinafter described, "
            "and waives all rights to dispute any unilateral amendments made at the "
            "sole discretion of the Employer, with automatic renewal unless terminated "
            "in writing with 90 days notice. This agreement includes a non-compete clause "
            "preventing the Employee from working in the same industry for 2 years post-termination."
        )
    ]

    print("=" * 65)
    print("  LEGAL DOCUMENT SIMPLIFICATION & RIGHTS ADVISOR CHATBOT")
    print("  IntersElite AI & ML Project | Built with Python & NLP")
    print("=" * 65)
    print()

    for i, query in enumerate(demo_queries, 1):
        print(f"[QUERY {i}]")
        if len(query) > 100:
            print(f"User: [Legal Document Pasted — {len(query)} characters]")
        else:
            print(f"User: {query}")
        print()
        response = get_response(query)
        print(f"Bot:\n{response}")
        print("-" * 65)
        print()

# ─────────────────────────────────────────────────────────────
# SECTION 6: INTERACTIVE CHATBOT (for Colab / Terminal)
# ─────────────────────────────────────────────────────────────

def run_chatbot():
    print("=" * 65)
    print("  LEGAL DOCUMENT SIMPLIFICATION & RIGHTS ADVISOR CHATBOT")
    print("  Type 'exit' to quit | Paste legal text (200+ chars) to simplify")
    print("=" * 65)

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Thank you for using the Legal Rights Advisor. Stay informed, stay empowered! ⚖️")
            break
        response = get_response(user_input)
        print(f"\nBot:\n{response}")

# ─────────────────────────────────────────────────────────────
# MAIN ENTRY POINT
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_demo()
    # Uncomment below line to run interactive chatbot:
    # run_chatbot()
