"""
Company Knowledge Base and Support Policies for Hiver Customer Support.
Used to ground AI email replies and evaluate factual faithfulness (preventing hallucination).
"""

KNOWLEDGE_BASE = {
    "billing_and_refunds": {
        "title": "Billing and Refund Policy",
        "policy": (
            "1. Refund Window: Annual subscriptions are eligible for a full refund within 14 days of purchase or renewal. "
            "Monthly subscriptions are non-refundable after billing, but can be canceled anytime to prevent future billing.\n"
            "2. Pro-rated Upgrades: Upgrading a plan mid-cycle is prorated automatically on the next invoice.\n"
            "3. Billing Errors: Duplicate charges or billing discrepancies are investigated within 24 hours and credited immediately upon verification.\n"
            "4. Maximum Discount/Credit Authority: Support agents can authorize up to 1 month credit for severe service disruptions. "
            "Any refund above $500 requires Finance Team escalation."
        )
    },
    "plans_and_limits": {
        "title": "Hiver Plans and Limits",
        "policy": (
            "1. Lite Plan: Up to 2 shared inboxes, 10 users, basic email tagging, collision detection.\n"
            "2. Pro Plan: Up to 5 shared inboxes, automated rules, SLA violations alerts, CSAT surveys, analytics.\n"
            "3. Elite Plan: Unlimited shared inboxes, HIPAA/SOC2 compliance features, custom integrations, dedicated success manager.\n"
            "4. Free Trial: All accounts start with a 14-day free trial of the Elite Plan. No credit card required."
        )
    },
    "gmail_integration_setup": {
        "title": "Gmail Integration & Shared Inbox Setup",
        "policy": (
            "1. Installation: Hiver operates natively inside Gmail via an official Chrome/Edge extension and Google Workspace Marketplace add-on.\n"
            "2. Syncing Delay: Initial sync of existing mailbox history takes 5 to 15 minutes depending on volume.\n"
            "3. Permissions Required: Requires Google Workspace admin authorization for email delegation and label sync.\n"
            "4. Missing Emails Troubleshooting: Ensure the user's Gmail filter is not archiving incoming emails automatically and that Chrome extension is updated to latest version."
        )
    },
    "sla_and_support_hours": {
        "title": "SLA and Support Coverage",
        "policy": (
            "1. Standard Support: 24/5 coverage (Monday 00:00 UTC to Friday 23:59 UTC). First response target < 4 hours.\n"
            "2. Elite Priority Support: 24/7/365 emergency coverage for critical P1 outages. First response target < 30 minutes.\n"
            "3. Escalation Path: P1 (System Down) -> P2 (Major Feature Impacted) -> P3 (Minor Bug / UI issue) -> P4 (Question / Feature Request)."
        )
    },
    "security_and_compliance": {
        "title": "Security & Data Privacy (GDPR / SOC2)",
        "policy": (
            "1. Security Certifications: SOC 2 Type II certified, ISO 27001 certified, and GDPR compliant.\n"
            "2. Email Storage: Hiver stores email metadata and notes; email body content remains within Google Workspace servers unless cached temporarily for search indexing.\n"
            "3. Data Deletion Requests: GDPR right-to-be-forgotten deletion requests are processed within 10 business days upon admin request."
        )
    },
    "account_lockout": {
        "title": "Account Access & Password Reset",
        "policy": (
            "1. Google OAuth: Authentication is handled entirely via Google OAuth / Google Workspace SSO. "
            "If locked out, users must reset their Google Workspace credentials via their IT administrator.\n"
            "2. Session Refresh: If extension reports 'Authentication Expired', sign out of Hiver extension, clear browser cookies for mail.google.com, and sign in again."
        )
    },
    "feature_requests": {
        "title": "Feature Requests & Roadmap",
        "policy": (
            "1. Submission: Support agents log all customer feature requests into the Product Feedback Portal.\n"
            "2. Commitment Policy: Never promise a specific release date unless formally published on the public roadmap.\n"
            "3. Workarounds: Always offer the best existing workaround if a direct feature is not yet available."
        )
    }
}

def get_relevant_knowledge(category: str = None, query: str = "") -> str:
    """
    Retrieves relevant knowledge base text for grounding the AI response.
    """
    results = []
    if category and category in KNOWLEDGE_BASE:
        item = KNOWLEDGE_BASE[category]
        results.append(f"[{item['title']}]\n{item['policy']}")
    
    # Also keyword match
    query_lower = query.lower()
    for key, item in KNOWLEDGE_BASE.items():
        if key == category:
            continue
        keywords = key.split("_")
        if any(kw in query_lower for kw in keywords) or any(w in item['policy'].lower() for w in query_lower.split() if len(w) > 4):
            results.append(f"[{item['title']}]\n{item['policy']}")
            
    if not results:
        # Return all policies summarized if no specific match
        for item in KNOWLEDGE_BASE.values():
            results.append(f"[{item['title']}]\n{item['policy']}")
            
    return "\n\n".join(results[:3])
