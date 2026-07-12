"""
Curated Default Dataset of Realistic Customer Support Email Scenarios for Hiver AI Challenge.
Includes diverse customer inquiries, metadata, key concerns, and expert human reference replies.
"""

DEFAULT_TICKETS = [
    {
        "ticket_id": "TICK-001",
        "customer_name": "Sarah Jenkins",
        "customer_email": "sarah.j@acme-logistics.com",
        "company": "Acme Logistics",
        "tier": "Pro",
        "category": "billing_and_refunds",
        "subject": "Request for refund on annual Pro renewal - charged yesterday",
        "customer_message": (
            "Hi Hiver Support,\n\n"
            "We noticed an auto-renewal charge of $2,400 on our corporate credit card yesterday for our annual Pro subscription. "
            "We actually meant to downgrade two of our unused seats before the renewal hit. "
            "Are we within the window to get a refund or adjustment for those 2 seats since the annual renewal just processed yesterday? "
            "Also, can you send us an updated invoice once adjusted?\n\n"
            "Thanks,\nSarah Jenkins\nVP of Operations, Acme Logistics"
        ),
        "key_concerns": [
            "Eligibility for refund/adjustment on annual subscription charged yesterday",
            "Adjusting seat count down by 2 seats",
            "Issuing an updated invoice"
        ],
        "reference_reply": (
            "Hi Sarah,\n\n"
            "Thank you for reaching out, and I would be glad to help you adjust your subscription.\n\n"
            "Since your annual Pro renewal was processed yesterday, you are well within our 14-day annual refund window. "
            "I have gone ahead and initiated a prorated refund for the 2 unused seats back to your corporate credit card, which you should see reflect within 3-5 business days.\n\n"
            "Additionally, I have updated your account billing to reflect the reduced seat count and attached your updated invoice to this email.\n\n"
            "Please let me know if you need any further adjustments to your team's setup!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-002",
        "customer_name": "David Chen",
        "customer_email": "dchen@fintechpulse.io",
        "company": "FinTech Pulse",
        "tier": "Elite",
        "category": "gmail_integration_setup",
        "subject": "Shared inbox emails not syncing for new team member",
        "customer_message": (
            "Hello team,\n\n"
            "We just added a new support specialist, Elena, to our 'support@fintechpulse.io' shared inbox in Hiver. "
            "She installed the Chrome extension and signed in with Google Workspace, but she says only emails from the last 10 minutes are showing up and older history seems missing. "
            "Is there a sync delay, or did we miss a permission setting during setup?\n\n"
            "Regards,\nDavid Chen\nIT Lead"
        ),
        "key_concerns": [
            "Explanation for missing older mailbox history after installation",
            "Expected initial sync time",
            "Troubleshooting steps if sync takes longer"
        ],
        "reference_reply": (
            "Hi David,\n\n"
            "Thanks for contacting Hiver Support! Welcome to Elena on your support team.\n\n"
            "What Elena is experiencing is completely normal. When a new user joins a shared inbox, the initial historical email sync typically takes between 5 to 15 minutes depending on the mailbox volume. "
            "During this initial window, recent emails appear first while historical threads sync in the background.\n\n"
            "Please ask Elena to keep her browser open for about 10-15 minutes and refresh Gmail. "
            "If older emails still do not appear after 15 minutes, please verify that her Google Workspace account has delegation permissions enabled or let us know so we can inspect her sync status.\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-003",
        "customer_name": "Marcus Vance",
        "customer_email": "mvance@vancehealth.org",
        "company": "Vance Health System",
        "tier": "Elite",
        "category": "security_and_compliance",
        "subject": "SOC2 Type II Report and GDPR data retention questionnaire",
        "customer_message": (
            "Hello Hiver Security & Support,\n\n"
            "We are undergoing our annual vendor compliance audit. Could you please confirm if Hiver is currently SOC 2 Type II certified? "
            "Also, our compliance officer wants to know how email body content is handled—does Hiver store our full Gmail email bodies on external servers, or does it remain within Google Workspace?\n\n"
            "Thank you,\nMarcus Vance\nCompliance Director"
        ),
        "key_concerns": [
            "Confirmation of SOC 2 Type II certification status",
            "Explanation of how email body content is stored and where it resides",
            "GDPR compliance posture"
        ],
        "reference_reply": (
            "Hi Marcus,\n\n"
            "Thank you for reaching out regarding your vendor compliance review.\n\n"
            "I can confirm that Hiver is fully SOC 2 Type II certified, ISO 27001 certified, and GDPR compliant. "
            "Regarding data storage: Hiver is built natively on top of Google Workspace. We store email metadata, shared tags, and internal notes, "
            "while your actual email body content remains securely within your Google Workspace servers (unless temporarily cached for search indexing purposes).\n\n"
            "If your compliance team requires a copy of our latest SOC 2 Type II report or NDA documentation, please let me know and I will send over our compliance portal link.\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-004",
        "customer_name": "Rachel Green",
        "customer_email": "rachel@brightdesign.studio",
        "company": "Bright Design Studio",
        "tier": "Lite",
        "category": "plans_and_limits",
        "subject": "Can we add a 3rd shared inbox on our Lite plan?",
        "customer_message": (
            "Hi,\n\n"
            "We currently have two shared inboxes (info@ and design@) on our Lite plan. "
            "We want to create a third shared inbox for billing@. Can we add one more shared inbox to our Lite plan, or do we need to upgrade to Pro? "
            "What features would we gain if we upgrade to Pro?\n\n"
            "Cheers,\nRachel"
        ),
        "key_concerns": [
            "Whether Lite plan allows 3 shared inboxes",
            "Upgrade requirement to Pro plan for 3+ shared inboxes",
            "Key additional features included in Pro plan"
        ],
        "reference_reply": (
            "Hi Rachel,\n\n"
            "Thanks for getting in touch! It's great to hear your team is expanding.\n\n"
            "Our Lite plan supports up to 2 shared inboxes. To add a third shared inbox (like billing@), you would need to upgrade to our Pro plan, which allows up to 5 shared inboxes.\n\n"
            "By upgrading to Pro, your team will also unlock several powerful features:\n"
            "• Automated rule-based email assignments\n"
            "• SLA alerts to prevent overdue customer emails\n"
            "• Customer satisfaction (CSAT) surveys\n"
            "• Advanced team performance analytics\n\n"
            "You can upgrade anytime directly from your Hiver Admin Panel under Billing. Let me know if you would like me to set up a quick walkthrough of the Pro features!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-005",
        "customer_name": "Liam O'Connor",
        "customer_email": "liam@cloudscale.ai",
        "company": "CloudScale AI",
        "tier": "Pro",
        "category": "account_lockout",
        "subject": "Extension says 'Authentication Expired' after password change",
        "customer_message": (
            "Hi Support,\n\n"
            "I recently updated my Google Workspace password as part of our company's 90-day rotation. "
            "Now my Hiver Chrome extension keeps showing an 'Authentication Expired' banner and won't let me assign emails. "
            "How do I fix this without losing my drafts or tags?\n\n"
            "Thanks,\nLiam"
        ),
        "key_concerns": [
            "How to resolve 'Authentication Expired' error after Google Workspace password rotation",
            "Assurance that existing tags or drafts will not be lost"
        ],
        "reference_reply": (
            "Hi Liam,\n\n"
            "Thanks for reaching out. When you rotate your Google Workspace password, the active OAuth session token for browser extensions requires a quick refresh.\n\n"
            "Here is how to resolve the 'Authentication Expired' banner in under a minute:\n"
            "1. Click the Hiver icon in your Chrome toolbar and select 'Sign Out'.\n"
            "2. Refresh your Gmail tab (mail.google.com).\n"
            "3. Click 'Sign in with Google' when prompted by Hiver to re-authenticate.\n\n"
            "Rest assured, all your shared tags, email assignments, and internal notes are stored safely in the cloud and will not be lost.\n\n"
            "Please let me know if the banner persists after signing back in!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-006",
        "customer_name": "Amira Patel",
        "customer_email": "amira@nexusglobal.co.uk",
        "company": "Nexus Global",
        "tier": "Elite",
        "category": "sla_and_support_hours",
        "subject": "URGENT: What are your priority support response SLAs for Elite customers?",
        "customer_message": (
            "Hi Hiver Team,\n\n"
            "We are preparing our internal escalation runbooks. Could you clarify what guaranteed SLA response time we have as an Elite plan customer for P1 critical outages vs standard P3 inquiries? "
            "Also, do you provide 24/7 coverage for emergencies?\n\n"
            "Best,\nAmira Patel\nHead of Support Operations"
        ),
        "key_concerns": [
            "Elite plan SLA response time for P1 critical outages",
            "SLA response time for standard inquiries",
            "Confirmation of 24/7/365 emergency support coverage"
        ],
        "reference_reply": (
            "Hi Amira,\n\n"
            "Thank you for contacting us. Here are the clear SLA commitments for your Elite plan subscription:\n\n"
            "• P1 Critical Outages / Emergency Support: You have 24/7/365 priority emergency coverage with a guaranteed first response target of under 30 minutes.\n"
            "• Standard Support (P3/P4 Inquiries): Covered 24/5 (Monday 00:00 UTC through Friday 23:59 UTC) with a first response target under 4 hours.\n\n"
            "If your team ever encounters an urgent P1 issue outside standard business hours, submitting a ticket marked as 'Critical Outage' immediately routes to our on-call priority engineering team.\n\n"
            "Please let me know if you need our formal SLA schedule document for your runbook!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-007",
        "customer_name": "Carlos Gomez",
        "customer_email": "carlos@iberiasolutions.es",
        "company": "Iberia Solutions",
        "tier": "Pro",
        "category": "feature_requests",
        "subject": "Feature request: Auto-tagging based on customer sentiment analysis",
        "customer_message": (
            "Hello,\n\n"
            "Our team loves Hiver rules! We were wondering if you plan to introduce AI-based customer sentiment tagging (e.g. automatically tagging emails as 'Urgent/Frustrated' vs 'Positive Feedback'). "
            "When will this feature be released on the roadmap?\n\n"
            "Thanks,\nCarlos"
        ),
        "key_concerns": [
            "Acknowledge feature request for AI sentiment tagging",
            "Roadmap timeline policy (no false release date promises)",
            "Current workaround using keyword-based automated rules"
        ],
        "reference_reply": (
            "Hi Carlos,\n\n"
            "Thank you for sharing this thoughtful suggestion! AI-powered sentiment tagging is indeed a fantastic concept for prioritizing customer support threads.\n\n"
            "I have logged your request with our Product Feedback Team. While we are actively expanding our AI automation features, we do not have a specific published release date for sentiment tagging on our public roadmap just yet.\n\n"
            "In the meantime, a great workaround is using Hiver's Automated Conditions rules to scan incoming email subjects and bodies for urgent keywords (e.g., 'urgent', 'broken', 'escalate', 'refund') and automatically apply a high-priority tag.\n\n"
            "We will keep you posted as our product team shares roadmap updates!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-008",
        "customer_name": "Hannah Abbott",
        "customer_email": "hannah@greenleaf-organics.com",
        "company": "Greenleaf Organics",
        "tier": "Lite",
        "category": "billing_and_refunds",
        "subject": "Monthly subscription refund request after cancellation",
        "customer_message": (
            "Hi Support,\n\n"
            "We canceled our monthly Lite subscription yesterday right after the new monthly billing charge went through. "
            "Can we please get a refund for this month's charge of $150?\n\n"
            "Thank you,\nHannah"
        ),
        "key_concerns": [
            "Policy on monthly subscription refunds",
            "Confirmation that future billing is stopped and service remains active through the billing period"
        ],
        "reference_reply": (
            "Hi Hannah,\n\n"
            "Thank you for reaching out to Hiver Support.\n\n"
            "Per our billing policy, monthly subscriptions are non-refundable once the billing cycle has processed. "
            "However, your cancellation is fully confirmed, meaning you will not be billed again, and your team retains full access to Hiver features through the end of your paid monthly billing period.\n\n"
            "If you experienced any technical issues that led to your cancellation, please let me know—I would be happy to see how we can assist!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-009",
        "customer_name": "Kenji Sato",
        "customer_email": "ksato@tokyotechlabs.jp",
        "company": "Tokyo Tech Labs",
        "tier": "Trial",
        "category": "plans_and_limits",
        "subject": "Question about free trial expiration and plan downgrade",
        "customer_message": (
            "Hello,\n\n"
            "We are on day 12 of our 14-day free trial. We tested all the Elite features, but our small team of 4 people only needs standard shared inbox functionality. "
            "What happens when our trial expires in 2 days? Will we be charged automatically, and how do we select the Lite plan?\n\n"
            "Thank you,\nKenji Sato"
        ),
        "key_concerns": [
            "Whether trial auto-charges without credit card",
            "How to select or transition to the Lite plan before or after trial expiration"
        ],
        "reference_reply": (
            "Hi Kenji,\n\n"
            "Thank you for testing Hiver! We are thrilled that you enjoyed exploring the platform during your trial.\n\n"
            "First, you will not be charged automatically when your 14-day trial expires. We do not require a credit card during the trial period, so there are no surprise charges.\n\n"
            "To select the Lite plan for your team of 4:\n"
            "1. Go to your Hiver Admin Panel -> Billing & Plan Settings.\n"
            "2. Choose the 'Lite Plan' and select your seat count (4 users).\n"
            "3. Enter your preferred payment method to activate your subscription without any service interruption.\n\n"
            "Please let me know if you need any assistance setting up your Lite plan!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    },
    {
        "ticket_id": "TICK-010",
        "customer_name": "Jessica Taylor",
        "customer_email": "jessica.t@taylormade-retail.com",
        "company": "TaylorMade Retail",
        "tier": "Pro",
        "category": "gmail_integration_setup",
        "subject": "Incoming emails bypassing inbox and getting archived automatically",
        "customer_message": (
            "Hi Hiver Support,\n\n"
            "Some of our customer support emails assigned to our 'support@' shared inbox aren't showing up in our primary Gmail inbox view—they seem to jump straight to 'All Mail'. "
            "Is Hiver archiving them automatically?\n\n"
            "Best,\nJessica"
        ),
        "key_concerns": [
            "Clarifying that Hiver does not archive emails automatically unless an explicit rule is configured",
            "Checking Gmail native filters that might skip the inbox",
            "Steps to inspect Hiver automated rules or Gmail filters"
        ],
        "reference_reply": (
            "Hi Jessica,\n\n"
            "Thank you for contacting us. Let's get this sorted out right away.\n\n"
            "Hiver does not automatically archive incoming emails unless an automated rule has been explicitly set up to do so. "
            "When emails bypass the primary Gmail inbox and appear only in 'All Mail', it is usually caused by one of two settings:\n\n"
            "1. Native Gmail Filters: Check Gmail Settings -> Filters and Blocked Addresses to ensure there isn't a rule set to 'Skip the Inbox (Archive it)'.\n"
            "2. Hiver Automated Rules: Check Hiver Admin Panel -> Automated Rules to see if any active rule is archiving incoming emails or closing tickets automatically upon arrival.\n\n"
            "If you check both and still see emails skipping the inbox, let us know and we will gladly inspect your mailbox logs!\n\n"
            "Best regards,\nCustomer Support Team\nHiver"
        )
    }
]
