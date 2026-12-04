"""CRM Assessment page (new): readiness, requirements and SugarAI fit before an implementation."""
from integ_page import F, sec

PAGE = {
 "file": "SugarAI CRM - CRM Assessment.docx", "folder": "SugarAI Assessment", "slug": "assessment",
 "doc_title": "SugarAI CRM - CRM Assessment Sub-page",
 "meta": {"title": "CRM Assessment Services in UAE | SugarAI | HLB HAMT",
          "description": "CRM assessment services in the UAE. HLB HAMT checks your readiness, requirements and fit for SugarAI, the AI CRM, with a clear plan before you invest.",
          "url": "/sugarai/assessment",
          "primary": "crm assessment, crm readiness assessment",
          "secondary": "crm assessment uae, crm needs assessment, crm requirements assessment, crm evaluation, crm gap analysis, crm implementation assessment, SugarAI CRM assessment"},
}


def sections():
    return [
     sec("Hero",
        F(("Eyebrow", "Services · CRM Assessment"), ("H1", "CRM Assessment Services for SugarAI"),
          ("Intro paragraph", "Know you're ready before you invest. HLB HAMT's CRM assessment reviews your goals, processes, data and systems, and shows whether SugarAI, the AI CRM, fits how your teams work. You get a clear recommendation and an implementation plan, from an Elite SugarAI partner serving the UAE and GCC."),
          ("Buttons", "Book a CRM assessment (primary) · Talk to our team (secondary)")),
        ("sub", "Hero side panel"),
        F(("Heading", "Ready for AI before you invest"), ("Sub-line", "See what SugarAI's AI can do with your data.")),
        ("table", ["Item", "Copy"], [
            ["Smart Prompts fit", "Next-step guidance mapped to how your sellers work."],
            ["Sugar Predict readiness", "ERP order history checked for buying-pattern signals."],
            ["Sugar Cube answers", "The questions your teams could ask their own data."]], [2475, 7305])),
     sec("Why SugarAI",
        F(("Eyebrow", "Why assess first"), ("H2", "A CRM assessment turns plans into decisions"),
          ("Intro", "A CRM readiness assessment gives every team the same picture before the project begins. Requirements are clear, the scope is right-sized and the budget is tied to outcomes.")),
        ("table", ["Figure", "Label", "Description"], [
            ["1,000+", "Leads to start AI predictions", "All Sugar Predict needs to begin spotting buying signals."],
            ["500+", "Opportunities to learn from", "Enough history for forecasts your sellers can trust."],
            ["3", "AI tools assessed", "Smart Prompts, Sugar Predict and Sugar Cube, checked against your data."]]], [1500, 3000, 5280])),
     sec("What we assess",
        F(("Eyebrow", "Scope"), ("H2", "What a CRM needs assessment covers")),
        ("sub", "Six cards (heading / copy):"),
        ("table", ["", "Heading", "Copy"], [
            ["1", "Goals and priorities", "What sales, service, marketing and leadership need the CRM to change."],
            ["2", "Processes", "How leads, deals, orders and cases move today, and what should improve."],
            ["3", "Data", "Where customer data lives, how complete it is and what should move to SugarAI."],
            ["4", "Systems and integration", "ERP, email, accounting and other tools the CRM must connect to."],
            ["5", "People and adoption", "Who will use the CRM, how, and what support they need."],
            ["6", "Security and deployment", "Access rules, data residency, and cloud or on-premise needs."]], [600, 3000, 6180]),
        ("para", "The seventh area, AI readiness, is covered in its own section below.")),
     sec("Our assessment process",
        F(("Eyebrow", "How HLB HAMT works"), ("H2", "Our CRM assessment process"),
          ("Intro", "A short, structured engagement with clear outputs at each step.")),
        ("sub", "Five-step process (step / what happens / your team's role / deliverable):"),
        ("table", ["Step", "What happens", "Your team's role", "Deliverable"], [
            ["01 Kick-off", "We agree goals, scope and the people to speak to.", "Name key contacts.", "Assessment plan"],
            ["02 Discovery", "Workshops with each team, plus a review of current tools and data.", "Join workshops and share sample data.", "Current-state summary"],
            ["03 Requirements", "Needs captured and ranked as must-have, should-have or could-have.", "Review and agree priorities.", "Ranked requirements list"],
            ["04 Fit and gap analysis", "Requirements matched to SugarAI, with gaps and options shown.", "Join a SugarAI walkthrough.", "Fit and gap report"],
            ["05 Recommendation", "Editions, deployment, phases and next steps presented.", "Agree the way forward.", "Recommendation and roadmap"]], [1900, 4000, 2100, 1780])),
     sec("Requirements by team",
        F(("Eyebrow", "CRM requirements"), ("H2", "CRM requirements we capture for each team"),
          ("Intro", "Every team's needs are written down, ranked and checked against SugarAI.")),
        ("table", ["Team", "Typical requirements"], [
            ["Sales", "Lead routing, pipeline stages, quotes, forecasts and next-step guidance."],
            ["Service", "Case handling, service levels, a customer portal and a knowledge base."],
            ["Marketing", "Campaigns, lead scoring, email journeys and handover to sales."],
            ["Finance", "Credit status, invoices, orders and links to the ERP."],
            ["IT", "Security, user roles, integrations, hosting and data residency."],
            ["Leadership", "Dashboards, KPIs and one view of every customer."]], [2600, 7180])),
     sec("AI readiness",
        F(("Eyebrow", "SugarAI CRM assessment"), ("H2", "Ready for AI from day one"),
          ("Intro", "Every assessment includes an AI readiness check, so SugarAI's AI has the data it needs once you go live.")),
        ("sub", "Four points (heading / copy):"),
        ("items", [
            ("Data for recommendations", "Which accounts, orders and activities Smart Prompts can learn from."),
            ("ERP buying signals", "Whether order history can feed Sugar Predict for cross-sell and churn signals."),
            ("Conversation capture", "Which emails and meetings Sugar Cube can summarise for each account."),
            ("Edition fit", "Core AI features come with Advanced+ and Premier+. We match editions to each team.")])),
     sec("Benefits",
        F(("Eyebrow", "Benefits"), ("H2", "What a CRM assessment gives you"), ("Intro", "What you gain from a structured CRM evaluation before you commit.")),
        ("sub", "Six cards (heading / copy):"),
        ("items", [
            ("Confident decisions", "Choose with evidence from your own teams and data."),
            ("The right scope", "Phase one covers what matters most, with room to grow."),
            ("A budget you can plan", "Costs tied to phases, editions and outcomes."),
            ("Agreement across teams", "Sales, finance and IT sign off the same requirements."),
            ("A faster implementation", "The build starts with decisions already made."),
            ("Clean data from the start", "Know what to clean, merge or leave behind before migration.")])),
     sec("CTA",
        F(("Eyebrow", "Get started"), ("H2", "Start your CRM project with clarity"),
          ("Body", "Tell us about your teams and goals, and we'll scope the assessment."), ("Button", "Book a CRM assessment"))),
     sec("When to assess",
        F(("Eyebrow", "Good times to assess"), ("H2", "When a CRM readiness assessment helps most")),
        ("table", ["Moment", "What the assessment gives you"], [
            ["Choosing your first CRM", "Clear requirements and a shortlist based on fit."],
            ["Moving from spreadsheets", "A data plan and a realistic first phase."],
            ["Replacing an existing CRM", "What to keep, what to change and how to move."],
            ["Expanding to new teams or countries", "Requirements for each team, in one plan."],
            ["Adding AI to your sales process", "The data and editions AI needs to help."]], [3600, 6180])),
     sec("What you receive",
        F(("Eyebrow", "Deliverables"), ("H2", "What's in your CRM assessment pack")),
        ("table", ["Deliverable", "What it contains"], [
            ["Current-state summary", "How your teams work today, and where the CRM will help."],
            ["Ranked requirements", "Every need, ranked by priority."],
            ["Fit and gap report", "What SugarAI covers as standard, through configuration or add-ons."],
            ["AI readiness review", "What SugarAI's AI can do with your data."],
            ["Recommendation and roadmap", "Editions, deployment, phases and next steps."]], [3200, 6580])),
     sec("Assessment or audit?",
        F(("Eyebrow", "Comparison"), ("H2", "CRM assessment or CRM audit: which do you need?")),
        ("table", ["", "CRM assessment", "CRM audit"], [
            ["Best for", "Planning or starting a CRM project", "A live SugarAI or SugarCRM system"],
            ["Main question", "Are we ready, and is SugarAI the right fit?", "What should we fix or improve?"],
            ["You receive", "Fit and gap report and roadmap", "Audit report and improvement roadmap"]], [2200, 3790, 3790])),
     sec("Pitfalls we avoid",
        F(("Eyebrow", "Lessons learned"), ("H2", "Common CRM selection pitfalls, and how we avoid them")),
        ("table", ["Pitfall", "How we avoid it"], [
            ["Choosing on a demo alone", "Requirements are tested against your own processes and data."],
            ["Building everything at once", "A phased plan starts with what matters most."],
            ["Leaving users out", "Sellers and service staff join the workshops."],
            ["Forgetting the data", "Data quality and migration are planned from the start."]], [4000, 5780])),
     sec("Proven"),
     sec("Related services",
        F(("Eyebrow", "Related services"), ("H2", "Explore more SugarAI services")),
        ("sub", "Service link cards:"),
        ("table", ["Card", "Copy", "Link to"], [
            ["CRM Consulting", "Plan the right CRM, editions and roadmap.", "/sugarai/consulting"],
            ["Implementation Services", "Configure SugarAI around how your teams sell.", "/sugarai/implementation"],
            ["CRM Migration", "Move from your existing CRM or Excel with history intact.", "/sugarai/migration"],
            ["Health Check & Audit", "Review a live CRM and plan improvements.", "/sugarai/health-check"]], [2600, 4680, 2500])),
     sec("CTA",
        F(("Eyebrow", "Get started"), ("H2", "Know you're ready before you invest."),
          ("Body", "Talk to our CRM assessment team in Dubai."), ("Button", "Talk to our team"))),
     sec("FAQ",
        F(("Eyebrow", "Common questions"), ("H2", "CRM assessment questions we are asked most.")),
        ("faq", [
            ("What is a CRM assessment?", "A structured review of your goals, processes, data and systems before a CRM project, ending with a clear recommendation and plan."),
            ("What is a CRM readiness assessment?", "It checks whether your people, data and systems are ready for a CRM, and what to prepare first."),
            ("How is a CRM needs assessment different from a CRM audit?", "A needs assessment comes before or during a rollout. An audit reviews a system that is already live."),
            ("What is a CRM gap analysis?", "A comparison of your requirements with what SugarAI does as standard, through configuration or with add-ons."),
            ("Do we need to have chosen SugarAI already?", "No. The assessment shows whether SugarAI fits your requirements before you commit."),
            ("Who should take part?", "Leaders and users from sales, service, marketing, finance and IT, so every team's needs are captured."),
            ("Can you assess cloud and on-premise options?", "Yes. We compare both against your security, data residency and IT needs."),
            ("Do you offer CRM assessment in the UAE on site?", "Yes. Workshops can take place on site, at our offices or online."),
            ("How long does a CRM assessment take?", "It depends on the number of teams and systems involved. We agree the timeline at kick-off."),
            ("Is a CRM assessment the same as CRM consulting?", "An assessment focuses on readiness and fit. CRM consulting covers wider strategy, licences and the long-term roadmap."),
            ("What happens after the assessment?", "You can take the roadmap into an implementation with HLB HAMT, or use it with your own team.")])),
    ]


def page():
    p = dict(PAGE, meta=dict(PAGE["meta"]))
    secs = sections()
    for i, s in enumerate(secs, 1):
        s["h"] = f"{i}. {s['h']}"
    p["sections"] = secs
    return p
