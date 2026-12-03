"""Second pass of depth for the six pages, applied after extras6.apply()."""
import extras6

ADD = {
 "support": ("How we roll out new releases", "Release adoption", "How we bring each SugarAI release to your teams", "New features only help if people know about them.",
    ("table", ["Step", "What we do"], [
        ["Review", "Read the release notes and pick what matters to you."],
        ["Test", "Check the release against your configuration and integrations."],
        ["Switch on", "Enable useful features, including new AI capabilities, at an agreed time."],
        ["Show users", "Short briefings or guides so teams use what's new."],
    ], [2600, 7180])),
 "training": ("Pitfalls we avoid", "Lessons learned", "Common training pitfalls, and how we avoid them", None,
    ("table", ["Pitfall", "How we avoid it"], [
        ["Generic product demos", "We train on your configuration, data and processes."],
        ["Training too early or too late", "Sessions are timed just before each team goes live."],
        ["One-off sessions", "Champions, guides and follow-ups keep learning going."],
        ["Forgetting managers", "Managers learn to coach from dashboards and AI insights."],
        ["Ignoring the AI", "Sellers practise acting on Smart Prompts in every session."],
    ], [4000, 5780])),
 "customization": ("Who changes what", "Ownership", "Who changes what after go-live", "Clear ownership keeps your system tidy and your team independent.",
    ("table", ["Change", "Who usually makes it"], [
        ["New fields, list views and dashboards", "Your trained admins, using no-code tools."],
        ["Simple workflows and alerts", "Your admins, with Automate."],
        ["Complex approvals and new modules", "HLB HAMT, with your sign-off."],
        ["Integrations and custom code", "HLB HAMT, in a test environment first."],
    ], [4300, 5480])),
 "integration": ("Pitfalls we avoid", "Lessons learned", "Common integration pitfalls, and how we avoid them", None,
    ("table", ["Pitfall", "How we avoid it"], [
        ["Unclear data ownership", "We agree which system owns each record before building."],
        ["Syncing everything", "Only the data sellers and the AI need is moved."],
        ["No error handling", "Failed records are flagged and retried, not lost."],
        ["Integration as an afterthought", "ERP scope is agreed at the start of the project."],
    ], [4000, 5780])),
 "health-check": ("Audit or assessment?", "Comparison", "CRM audit or CRM assessment: which do you need?", None,
    ("table", ["", "CRM audit", "CRM assessment"], [
        ["Best for", "A live SugarAI or SugarCRM system", "Planning or starting a CRM rollout"],
        ["Main question", "What should we fix or improve?", "Are we ready, and is SugarAI the right fit?"],
        ["Looks at", "Configuration, data, adoption, integrations, security", "Requirements, processes, data and AI readiness"],
        ["You receive", "Audit report and improvement roadmap", "Readiness findings and implementation plan"],
    ], [2200, 3790, 3790])),
}

FAQ_REWRITE = {
 "consulting": {
   "Why work with a CRM consultant in the UAE?": "Local advisers understand how businesses here sell, the central role of ERP and the compliance questions that shape CRM design, and can meet your teams in person.",
 },
 "support": {
   "Do you support SugarAI systems you didn't implement?": "Yes. We start with a review and a handover document, so we understand your setup, customizations and integrations before taking over day-to-day support.",
   "Do you handle SugarAI releases and upgrades?": "Yes. We review each release, test it against your configuration and integrations, switch on what helps and show users what's new.",
   "Can you make changes as well as fix issues?": "Yes. Agreed enhancements such as new fields, workflows, reports and automations are part of managed services, delivered through a simple change process.",
   "What is CRM optimization?": "Regular reviews of data quality, performance, workflows and adoption, with improvements made each month so SugarAI keeps getting more useful.",
 },
 "training": {
   "Is training included in implementation?": "Yes. Every implementation includes role-based training for users, managers and admins, timed just before each team goes live.",
   "Can you train teams already using SugarCRM?": "Yes. We run refresher and new-feature training for existing systems, including the AI features many teams haven't used yet.",
   "How do you train people on the AI features?": "With real scenarios from your own accounts: acting on Smart Prompts, asking Sugar Cube questions and preparing meetings with AI summaries.",
   "What materials do we keep?": "Role guides, process cheat sheets and an AI quick guide built around your system, plus curated Sugar University and SugarClub links.",
 },
 "customization": {
   "What can be customized in SugarAI?": "Modules, fields, layouts, workflows, approvals, quotes, dashboards, reports and integrations, through no-code configuration, add-ons or custom development.",
   "Do you build custom modules?": "Yes. We've built partner, customer survey and loan management modules, among others, each linked to the right accounts and contacts.",
   "Can you customize an existing SugarCRM system?": "Yes. We start by reviewing what's already there, then build on it, simplify it or remove what's no longer used.",
   "Are there ready-made add-ons?": "Yes. The Sugar Marketplace has hundreds of add-ons, and we check them before building anything new, which often saves time and cost.",
 },
 "integration": {
   "Can SugarAI integrate with our ERP?": "Very likely. SugarAI has 180+ ready-built ERP connectors, including SAP, Sage, Microsoft Business Central, Epicor and SYSPRO, and its open APIs cover most other systems.",
   "Should our integration be one-way or two-way?": "It depends on which system owns each record. Customer details might sync both ways, while orders and invoices usually flow from the ERP into SugarAI.",
 },
 "health-check": {
   "What is a CRM audit?": "A structured review of your CRM's configuration, data quality, adoption, integrations and security, ending with recommendations ranked by impact and effort.",
   "What do we receive?": "An audit report with an executive summary, a scorecard, detailed findings, an AI readiness review and a recommended roadmap.",
   "Can you fix the issues you find?": "Yes. Our support, customization and training teams can act on the recommendations, or your own team can use the roadmap.",
 },
}

CARD_REWRITE = {
 "training": {
   "Live sessions": "Instructor-led training on site, at our offices or online, for groups or individuals.",
   "Hands-on workshops": "Practice on your own configuration and sample data, with real tasks.",
   "Short videos": "Quick refreshers people can watch whenever they need them.",
 },
 "health-check": {
   "Configuration": "Modules, fields, layouts and customizations, and whether they still fit how you work.",
   "Data quality": "Duplicates, empty fields, outdated records and missing links between records.",
   "Adoption and usage": "Who uses SugarAI, how often, and which features help or get ignored.",
 },
 "customization": {
   "Fields and layouts": "Screens arranged around how each team works, with only the fields they need.",
   "Dashboards and reports": "Role-based views that leaders and sellers actually use every day.",
 },
}


def apply():
    pages = extras6.apply()
    for page in pages:
        slug = page["slug"]
        secs = page["sections"]
        for s in secs:
            s["h"] = s["h"].split(". ", 1)[1]
        if slug in ADD:
            h, eb, h2, intro, tbl = ADD[slug]
            f = [("Eyebrow", eb), ("H2", h2)] + ([("Intro", intro)] if intro else [])
            prov = next(i for i, s in enumerate(secs) if s["h"] == "Proven")
            secs.insert(prov, {"h": h, "blocks": [("fields", f), tbl]})
        for s in secs:
            for i, b in enumerate(s["blocks"]):
                if b[0] == "faq":
                    s["blocks"][i] = ("faq", [(q, FAQ_REWRITE.get(slug, {}).get(q, a)) for q, a in b[1]])
                if b[0] == "table" and b[1] == ["", "Heading", "Copy"]:
                    s["blocks"][i] = ("table", b[1], [[n, h, CARD_REWRITE.get(slug, {}).get(h, c)] for n, h, c in b[2]], b[3])
                if b[0] == "note_line":
                    s["blocks"][i] = ("para", b[1])
        for i, s in enumerate(secs, 1):
            s["h"] = f"{i}. {s['h']}"
    return pages
