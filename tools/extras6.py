"""Depth added to the six pages: team-role columns, benefits, one extra section each, fuller FAQs."""
import pages6 as P

ROLES = {
 "consulting": ["Share goals, current tools and key contacts.", "Give access to data and reports.", "Join design workshops.", "Review and challenge the options.", "Agree the roadmap and next step."],
 "support": ["Name your key contacts.", "Agree priorities and response times.", "Raise requests through one channel.", "Join the service review.", "Share upcoming business changes."],
 "training": ["Confirm teams, roles and dates.", "Share sample data and processes.", "Release people to attend.", "Name a champion in each team.", "Review adoption with us."],
 "customization": ["Explain the business need.", "Approve the specification.", "Join sprint demos.", "Test with real scenarios.", "Confirm release timing."],
 "integration": ["Share system details and owners.", "Agree which system owns each record.", "Provide test access to each system.", "Check results with real data.", "Report anything unexpected."],
 "health-check": ["Agree scope and give read-only access.", "Answer configuration questions.", "Make users available for short interviews.", "Review draft findings.", "Agree which actions to take first."],
}

BENEFITS = {
 "consulting": ("Benefits", "What CRM consulting gives you", "Six things clients take away from our CRM consulting services.", [
    ("Agreement across teams", "Sales, finance and IT sign off the same priorities before work begins."),
    ("A budget you can defend", "Costs tied to phases and outcomes, not open-ended build time."),
    ("Lower licence spend", "Editions matched to roles, so you pay for what each team uses."),
    ("Processes worth automating", "Broken steps fixed first, so automation speeds up the right work."),
    ("AI with data to work on", "Data gaps closed before you rely on AI recommendations."),
    ("A faster implementation", "The build starts with decisions already made."),
 ]),
 "support": ("Benefits", "What managed services give you", "Why businesses choose ongoing CRM managed services over ad-hoc fixes.", [
    ("Predictable support", "One plan and one contact, instead of searching for help each time."),
    ("A CRM that keeps improving", "Monthly changes keep SugarAI in step with your business."),
    ("Higher adoption", "Problems are fixed quickly, so users keep trusting the system."),
    ("Cleaner data", "Regular reviews stop duplicates and gaps from building up."),
    ("Clear reporting", "A regular service review report shows usage, adoption and open items."),
    ("Less risk", "Knowledge sits with a team, not one person."),
 ]),
 "training": ("Benefits", "What good SugarAI training changes", "Results you can expect when every role is trained properly.", [
    ("Faster adoption", "People use SugarAI from day one instead of working around it."),
    ("Better data", "Users understand why each field matters, so records stay complete."),
    ("More value from AI", "Sellers act on Smart Prompts instead of ignoring them."),
    ("Confident managers", "Coaching and forecasting based on what the CRM shows."),
    ("Self-sufficient admins", "Simple changes made in-house, without waiting."),
    ("Faster ramp-up", "New joiners learn the system and their accounts quickly."),
 ]),
 "customization": ("Benefits", "What well-built customization gives you", "The difference between customization that helps and customization that holds you back.", [
    ("A CRM that fits", "Screens and processes match how your teams work."),
    ("Less manual work", "Automations and custom modules replace spreadsheets and emails."),
    ("Easy upgrades", "Upgrade-safe changes keep new SugarAI features coming."),
    ("Lower running costs", "Configuration first means less code to maintain."),
    ("Better data", "Custom fields and rules capture what your business needs."),
    ("In-house control", "Trained admins handle routine changes themselves."),
 ]),
 "integration": ("Benefits", "What CRM integration gives you", "What changes when SugarAI is connected to the systems you already run.", [
    ("One customer picture", "Orders, invoices, emails and meetings on one account record."),
    ("No double entry", "Data entered once flows where it's needed."),
    ("Faster quotes", "Prices and stock available inside the CRM."),
    ("Smarter AI", "Smart Prompts and Sugar Predict work from real buying data."),
    ("Accurate reporting", "Leaders see CRM and ERP numbers that match."),
    ("Fewer errors", "Automated sync removes copy-and-paste mistakes."),
 ]),
 "health-check": ("Benefits", "What a CRM audit gives you", "What you gain from a structured review of your CRM.", [
    ("A clear starting point", "An honest view of what works and what doesn't."),
    ("Priorities, not a wish list", "Actions ranked by impact and effort."),
    ("Better data", "A plan to remove duplicates and fill gaps."),
    ("Higher adoption", "Barriers that stop people using SugarAI identified."),
    ("Lower risk", "Security and access issues found early."),
    ("AI readiness", "Know what it takes to get value from SugarAI's AI."),
 ]),
}

EXTRA = {
 "consulting": ("What you receive", "Deliverables", "What you receive from a consulting engagement", None,
    ("table", ["Deliverable", "What it contains"], [
        ["Current-state summary", "How your teams sell and serve today, and where they lose time."],
        ["Requirements list", "What the CRM must do, ranked by importance."],
        ["Solution outline", "Processes, data model and CRM and ERP flows."],
        ["Licence plan", "Recommended editions and add-ons for each team."],
        ["Phased roadmap", "What to build first, with timeline and budget."],
    ], [3200, 6580])),
 "support": ("What support covers", "Coverage", "What SugarAI support covers day to day", "Typical requests we deal with every month.",
    ("table", ["Area", "Examples"], [
        ["Users", "New starters, leavers, password resets and role changes."],
        ["Data", "Imports, clean-ups, duplicate merges and field updates."],
        ["Processes", "Workflow changes, approval rules and new automations."],
        ["Reporting", "New reports, dashboard changes and target updates."],
        ["Integrations", "Sync errors, mapping changes and new connections."],
    ], [2600, 7180])),
 "training": ("Your training pack", "Materials", "What your team keeps after training", "Everything is built around your own SugarAI setup.",
    ("table", ["Item", "What it covers"], [
        ["Role guides", "Step-by-step guides for sellers, managers and admins."],
        ["Process cheat sheets", "One-page guides for your key processes."],
        ["AI quick guide", "How to act on Smart Prompts and ask Sugar Cube questions."],
        ["Recorded sessions", "Recordings of live sessions where agreed."],
        ["Learning links", "Curated Sugar University and SugarClub resources."],
    ], [2800, 6980])),
 "customization": ("Examples from our projects", "Examples", "Customization examples from our projects", "Real SugarCRM customizations HLB HAMT has delivered.",
    ("table", ["Project", "What we built", "What changed"], [
        ["Remote tech support provider", "Partner, customer, opportunity and survey modules with automatic call routing.", "Calls reach the right agent automatically."],
        ["Financial services firm", "Loan request management, workflow automation and custom reporting.", "Loan requests tracked end to end without paper forms."],
        ["MRO distributor", "A central customer database, sales workflows and customer segmentation.", "One shared customer view for every seller."],
    ], [2600, 4880, 2300])),
 "integration": ("Three ways to connect CRM and ERP", "CRM and ERP", "Three ways to connect CRM and ERP", "Businesses usually choose between three approaches.",
    ("table", ["Approach", "What it means", "Watch out for"], [
        ["Separate CRM, custom integration", "Choose each system freely and connect them.", "Integration effort and ongoing maintenance."],
        ["CRM module inside the ERP", "Use the basic CRM features your ERP includes.", "Limited sales features and guidance."],
        ["CRM and ERP built to work together", "A dedicated CRM with ready-built ERP capabilities.", "Check which ERPs and versions are supported."],
    ], [2900, 3700, 3180])),
 "health-check": ("Your audit report", "Deliverables", "What's in your CRM audit report", None,
    ("table", ["Section", "What it shows"], [
        ["Executive summary", "The main findings and top recommendations."],
        ["Scorecard", "Configuration, data, adoption, integrations and security rated."],
        ["Detailed findings", "Each issue with evidence and business impact."],
        ["AI readiness", "What's needed to get value from SugarAI's AI."],
        ["Roadmap", "Quick wins and longer-term actions, ranked."],
    ], [2800, 6980])),
}

FAQ_MORE = {
 "consulting": ("What makes HLB HAMT different as a CRM consultant?", "We combine CRM expertise with HLB HAMT's audit and advisory background, and we also implement SugarAI, SAP and Sage."),
 "support": ("What's included in a support review?", "A look at usage, adoption, data quality and open issues, with a short list of improvements for the coming months."),
 "training": ("Do you offer SugarAI training for new joiners later?", "Yes. Refresher and new-joiner sessions can be booked at any time, and your guides stay with you."),
 "customization": ("How do you decide between configuration and code?", "We check configuration, Automate and Marketplace add-ons first. Code is used only when they can't meet the need."),
 "integration": ("Do you integrate SugarAI with SAP and Sage?", "Yes. HAMT is an SAP and Sage partner, so we understand both sides of the integration."),
 "health-check": ("How long does a CRM audit take?", "It depends on the size of your system and the number of teams. We agree the timeline at kick-off."),
}


def apply():
    for page in P.PAGES:
        slug = page["slug"]
        secs = page["sections"]
        # strip numbering, re-add later
        for s in secs:
            s["h"] = s["h"].split(". ", 1)[1]
        # team role column in the process table
        for s in secs:
            for i, b in enumerate(s["blocks"]):
                if b[0] == "table" and b[1] == ["Step", "What happens", "Deliverable"]:
                    rows = [[r[0], r[1], role, r[2]] for r, role in zip(b[2], ROLES[slug])]
                    s["blocks"][i] = ("table", ["Step", "What happens", "Your team's role", "Deliverable"], rows, [1900, 4000, 2100, 1780])
                if b[0] == "sub" and b[1].startswith("Five-step process"):
                    s["blocks"][i] = ("sub", "Five-step process (step / what happens / your team's role / deliverable):")
        # benefits before the first CTA, extra section before Proven
        eb, h2, intro, items = BENEFITS[slug]
        ben = {"h": "Benefits", "blocks": [("fields", [("Eyebrow", eb), ("H2", h2), ("Intro", intro)]), ("sub", "Six cards (heading / copy):"), ("items", items)]}
        first_cta = next(i for i, s in enumerate(secs) if s["h"] == "CTA")
        secs.insert(first_cta, ben)
        h, eb, h2, intro, tbl = EXTRA[slug]
        f = [("Eyebrow", eb), ("H2", h2)] + ([("Intro", intro)] if intro else [])
        ext = {"h": h, "blocks": [("fields", f), tbl]}
        prov = next(i for i, s in enumerate(secs) if s["h"] == "Proven")
        secs.insert(prov, ext)
        # one more FAQ, placed before the last question
        fq = next(b for b in secs[-1]["blocks"] if b[0] == "faq")[1]
        fq.insert(len(fq) - 1, FAQ_MORE[slug])
        for i, s in enumerate(secs, 1):
            s["h"] = f"{i}. {s['h']}"
    return P.PAGES
