STAT_NOTE = ("Writer note: the first three results come from HAMT Infotech's published SugarCRM case studies "
             "(remote tech support provider, financial services firm, MRO distributor); link each to its case "
             "study. Creative Foam is a SugarAI customer story shown in the HLB HAMT x SugarAI webinar of "
             "22 October 2026.")

METHODS = [
    {"name": "Guided Low-Touch onboarding",
     "tagline": "Live in days, using the best practices built into SugarAI.",
     "best": "Teams of up to about 20 users with a standard sales process and no integrations at the start.",
     "time": "Live within 5 days, with 30 days of guidance",
     "steps": [
        ("Welcome pack", "Within 24 hours: your login, a how-to guide, a data import template and your advisor's calendar."),
        ("Introduction call", "We walk you through SugarAI, set up your users and explain how to import your data."),
        ("Go live", "Your users and starting data are live in SugarAI within five days."),
        ("30 days of guidance", "Weekly check-ins plus extra sessions when you need them, up to eight in total."),
        ("Handover", "We confirm your goals are met and hand over to ongoing support."),
     ]},
    {"name": "Hybrid CRM onboarding",
     "tagline": "A working system in 30 days, then more added in short sprints.",
     "best": "Teams of 20 or more that need ERP or other integrations, approval workflows, extra modules or detailed access rules.",
     "time": "First release in 30 days, then 30-day sprints",
     "steps": [
        ("Scope and sprint plan", "We agree what is standard and what will be added, with timelines in a Statement of Work."),
        ("First release in 30 days", "A working system with your data and users, while the next sprints are planned in parallel."),
        ("30-day sprints", "Each sprint builds, tests and launches new capabilities, such as ERP integration or approvals."),
        ("Train and review", "Users are trained on every new capability, and each sprint ends with a review."),
        ("Close and handover", "A final review, then handover to ongoing support."),
     ]},
    {"name": "Tailored solution approach",
     "tagline": "A CRM designed around your business, delivered in phases.",
     "best": "Organisations with 50 or more users, several entities or countries, or a wider business transformation.",
     "time": "Design in 30 days, then sprints, testing and go-live",
     "steps": [
        ("Solution design (30 days)", "Workshops, requirements and a solution design document, with the sprint plan agreed."),
        ("Build in 30-day sprints", "Configuration and integrations delivered and reviewed sprint by sprint."),
        ("Testing and training (20–30 days)", "User acceptance testing, integration testing, data checks and end-user training."),
        ("Go-live (2–5 days)", "Final data load, final checks and launch."),
        ("Support and growth", "We confirm your outcomes, then continue with support and the next phases."),
     ]},
]

meth_blocks = []
for m in METHODS:
    meth_blocks += [
        ("sub", m["name"]),
        ("fields", [("Tagline", m["tagline"]), ("Best for", m["best"]), ("Timeline", m["time"])]),
        ("table", ["Step", "What happens"], [[a, b] for a, b in m["steps"]], [2600, 7180]),
    ]

IMPLEMENTATION = {
"file": "SugarAI CRM - Implementation Services.docx",
"doc_title": "SugarAI CRM - Implementation Services Sub-page",
"meta": {
    "title": "SugarAI Implementation Services | CRM Implementation in UAE | HLB HAMT",
    "description": "SugarAI implementation services from HLB HAMT, an Elite SugarAI partner. CRM implementation in the UAE with Guided Low-Touch, Hybrid and Tailored methodologies.",
    "url": "/sugarai/implementation",
    "primary": "SugarAI implementation services",
    "secondary": "crm implementation in uae, crm implementation partner, SugarCRM implementation partner, AI CRM implementation, CRM implementation methodology, SugarAI partner UAE",
},
"writer_note": ("Writer notes: (1) Built on the hlbhamt.com SugarAI page template. (2) The three methodologies are "
                "SugarAI's Guided Low-Touch, Hybrid and Tailored Solution methodologies, written as HLB HAMT's "
                "implementation process. Show them as three tabs. (3) Only features available today are mentioned. "
                "(4) HAMT figures are from HAMT's webinar slides of 22 October 2026."),
"sections": [
 {"h": "1. Hero", "blocks": [
    ("fields", [
        ("Eyebrow", "Services · Implementation"),
        ("H1", "SugarAI Implementation Services"),
        ("Intro paragraph", "HLB HAMT is an Elite SugarAI partner providing SugarAI implementation services and CRM implementation in the UAE. We implement SugarAI (formerly SugarCRM) with a methodology matched to your size, connect your ERP, bring in your data and switch on the AI that tells sellers what to do next."),
        ("Buttons", "Plan your implementation (primary) · Compare our methodologies (secondary)"),
    ]),
    ("sub", "Hero side panel"),
    ("fields", [
        ("Heading", "Three ways to implement SugarAI"),
        ("Sub-line", "Start at the pace and depth that fits your business."),
    ]),
    ("table", ["Item", "Copy"], [
        ["Guided Low-Touch", "Live in days with SugarAI's built-in best practices."],
        ["Hybrid", "A working system in 30 days, then more in sprints."],
        ["Tailored", "Designed around your business, delivered in phases."],
    ], [2475, 7305]),
 ]},
 {"h": "2. Why SugarAI", "blocks": [
    ("fields", [
        ("Eyebrow", "Why implementation matters"),
        ("H2", "CRM success is decided during implementation"),
        ("Intro", "CRM success is built during implementation: a system that reflects how your teams sell, connects to your ERP and launches with the people who use it. With an AI CRM it matters even more."),
    ]),
    ("table", ["Figure", "Label", "Description"], [
        ["48%", "Adoption we help you raise", "Sales reps who use their CRM consistently today. We make SugarAI part of every seller's day."],
        ["76%", "Data we help you clean up", "CRM users who see gaps in their CRM data. Clean migration and connected ERP data close them."],
        ["5 days", "To go live", "With Guided Low-Touch onboarding, users and data are live within five days."],
    ], [1500, 3000, 5280]),
 ]},
 {"h": "3. Our implementation methodologies", "blocks": [
    ("fields", [
        ("Eyebrow", "How HLB HAMT works"),
        ("H2", "Our SugarAI implementation methodologies"),
        ("Intro", "Every project starts with a working system and ends with your goals confirmed. What happens in between depends on your size and needs, so we use one of three proven methodologies."),
    ]),
    ("sub", "Three tabs (one per methodology):"),
 ] + meth_blocks},
 {"h": "4. What's included", "blocks": [
    ("fields", [
        ("Eyebrow", "Scope"),
        ("H2", "What every SugarAI implementation includes"),
        ("Intro", "One team covers every workstream."),
    ]),
    ("sub", "Six cards (heading / copy):"),
    ("table", ["", "Heading", "Copy"], [
        ["1", "A named contact", "One person who owns your project, runs the plan and keeps you updated every week."],
        ["2", "Process and data design", "Pipeline stages, quotes, approvals and account hierarchies agreed with your teams."],
        ["3", "Configuration and automation", "Sugar Sell, Serve and Market set up for your processes, with approvals and follow-ups automated."],
        ["4", "ERP and email integration", "SAP, Sage, Microsoft Business Central and others, plus Outlook or Gmail."],
        ["5", "Data migration", "Records, history and attachments moved from Excel or your current CRM."],
        ["6", "Training", "Role-based sessions for users, managers and admins, with guides your team can keep."],
    ], [700, 2900, 6180]),
 ]},
 {"h": "5. From 360° to 3.6°", "blocks": [
    ("fields", [
        ("Eyebrow", "AI-ready implementation"),
        ("H2", "From 360° of data to the 3.6° that matters"),
        ("Intro", "SugarAI's AI turns everything you know about a customer into one clear next step for each seller. Our implementation is what makes that journey possible, stage by stage."),
    ]),
    ("sub", "Three stages with graphic (degree / what it means / what we implement):"),
    ("table", ["Degree", "What it means", "What we implement"], [
        ["360°", "Every order, invoice, email, meeting and case.", "We connect your ERP, email and calendar and migrate your history onto one account-centric record."],
        ["36°", "The accounts, deals and changes that matter to each person today.", "We design pipelines, views and dashboards around each team, so people see only what matters."],
        ["3.6°", "The next action, and the reason for it.", "We switch on Smart Prompts and Sugar Cube, tune them to your data and have managers check them before go-live."],
    ], [1300, 3900, 4580]),
 ]},
 {"h": "6. SugarAI advantages", "blocks": [
    ("fields", [
        ("Eyebrow", "SugarAI advantages"),
        ("H2", "What SugarAI brings to your implementation"),
        ("Intro", "Built-in capabilities that make implementation faster."),
    ]),
    ("sub", "Six cards (heading / copy):"),
    ("items", [
        ("AI included, not a separate project", "Core AI features come with Advanced+ and Premier+, with no usage charges."),
        ("180+ ready-built ERP connectors", "Less custom integration work and faster access to order data."),
        ("ERP insights in days", "Sugar Predict can be ready in under a week from your ERP data export."),
        ("Built for complex accounts", "Multiple account owners and shipping addresses come as standard, with fewer custom modules."),
        ("Data captured from day one", "Zoom and Teams transcripts and Mobile Smart Notes fill the CRM automatically."),
        ("Recommendations you can check", "Every recommendation shows its reason, so managers can validate it during testing."),
    ]),
 ]},
 {"h": "7. CTA", "blocks": [
    ("fields", [
        ("Eyebrow", "Get started"),
        ("H2", "Not sure which methodology fits?"),
        ("Body", "Share your team size, systems and goals, and we'll recommend an approach."),
        ("Button", "Plan your implementation"),
    ]),
 ]},
 {"h": "8. Pitfalls we avoid", "blocks": [
    ("fields", [
        ("Eyebrow", "Lessons learned"),
        ("H2", "Common implementation pitfalls, and how we avoid them"),
    ]),
    ("table", ["Pitfall", "How we avoid it"], [
        ["Rebuilding the old CRM in a new system", "We start from SugarAI's best practices and only add what your business needs."],
        ["Migrating messy data", "Duplicates and dead records are removed before the final load."],
        ["Treating ERP integration as an afterthought", "ERP scope is agreed at the start, because sellers and the AI depend on it."],
    ], [4000, 5780]),
 ]},
 {"h": "9. Proven", "blocks": [
    ("fields", [
        ("Eyebrow", "Proven"),
        ("H2", "Results from SugarAI implementations"),
        ("Intro", "Outcomes from HLB HAMT projects and SugarAI customers."),
    ]),
    ("sub", "Stat row:"),
    ("table", ["Figure", "Label"], [
        ["70%", "Shorter call wait times for a remote tech support provider"],
        ["70%", "Less manual paperwork for a financial services firm"],
        ["25%", "Higher sales rep productivity for an MRO distributor"],
        ["44%", "Above annual sales goal for Creative Foam, a manufacturer"],
    ], [2475, 7305]),
    ("note", STAT_NOTE),
 ]},
 {"h": "10. Related services", "blocks": [
    ("fields", [("Eyebrow", "Related services"), ("H2", "Explore more SugarAI services")]),
    ("sub", "Service link cards:"),
    ("table", ["Card", "Copy", "Link to"], [
        ["Integration Services", "Connect SugarAI to your ERP and business systems.", "/sugarai/integration"],
        ["Training & User Adoption", "Get every team using SugarAI daily.", "/sugarai/training"],
        ["Support & Managed Services", "Ongoing help after go-live.", "/sugarai/support"],
        ["CRM Health Check", "Already on SugarAI? Find what to improve.", "/sugarai/health-check"],
    ], [2600, 4680, 2500]),
    ("note", "Writer note: link each card to the live URL once the page is published."),
 ]},
 {"h": "11. CTA", "blocks": [
    ("fields", [
        ("Eyebrow", "Get started"),
        ("H2", "Start your SugarAI implementation with a clear plan."),
        ("Body", "Talk to our SugarAI team in Dubai about your scope and timeline."),
        ("Button", "Talk to our SugarAI team"),
    ]),
 ]},
 {"h": "12. FAQ", "blocks": [
    ("fields", [("Eyebrow", "Common questions"), ("H2", "SugarAI implementation questions we are asked most.")]),
    ("faq", [
        ("How long does a SugarAI implementation take?", "Guided Low-Touch goes live within five days. Hybrid delivers a working system in 30 days, then 30-day sprints. Tailored starts with a 30-day design phase."),
        ("Which methodology is right for us?", "It depends on your users, integrations and processes. Smaller teams with a standard process suit Guided Low-Touch; teams needing integrations suit Hybrid; larger, multi-entity programmes suit Tailored."),

        ("Is HLB HAMT an official SugarAI partner?", "Yes. HLB HAMT is an Elite SugarAI partner and CRM implementation partner, founded in Dubai in 1999. We also implement SAP and Sage, so CRM and ERP work sits with one team."),

        ("Can you connect SugarAI to our ERP?", "Yes. SugarAI has 180+ ready-built ERP connectors, with one-way or two-way sync."),
        ("Which SugarAI edition do we need for the AI features?", "Smart Prompts, Sugar Cube, AI Summaries, Meeting Preparation and AI Analytics come with Advanced+ and Premier+. We recommend the right edition during scoping."),
        ("How do you make sure our team uses SugarAI?", "Role-based training, champions in each team and check-ins after go-live. Daily AI guidance also gives sellers a reason to log in."),
        ("What happens after go-live?", "We confirm your goals are met, then continue with ongoing support and a named contact."),
    ]),
 ]},
]}
