"""Framework for the new SugarAI sub-pages (products, AI features, migration, integrations,
solutions, industry, suggestions). Each page is a compact spec; this module turns it into the
same page structure as the service pages and registers its Proven figures."""
import proven_all

F = lambda *kv: ("fields", list(kv))
REL = {
 "implementation": ("Implementation Services", "Configure SugarAI around how your teams sell.", "/sugarai/implementation"),
 "migration": ("CRM Migration", "Move to SugarAI with your history intact.", "/sugarai/migration"),
 "consulting": ("CRM Consulting", "Plan the right CRM, editions and roadmap.", "/sugarai/consulting"),
 "support": ("Support & Managed Services", "Ongoing help and optimization after go-live.", "/sugarai/support"),
 "training": ("Training & User Adoption", "Get every team using SugarAI daily.", "/sugarai/training"),
 "customization": ("Customization & Development", "Modules, fields and workflows built cleanly.", "/sugarai/customization"),
 "integration": ("Integration Services", "Connect SugarAI to ERP, email and more.", "/sugarai/integration"),
 "health-check": ("Health Check & Audit", "Review a live CRM and plan improvements.", "/sugarai/health-check"),
 "assessment": ("CRM Assessment", "Check readiness and fit before you invest.", "/sugarai/assessment"),
 "sugar-sell": ("Sugar Sell", "Precision selling with AI guidance for every seller.", "/sugarai/sugar-sell"),
 "sugar-serve": ("Sugar Serve", "Customer service CRM with cases, SLAs and a portal.", "/sugarai/sugar-serve"),
 "sugar-market": ("Sugar Market", "B2B marketing automation that feeds the pipeline.", "/sugarai/sugar-market"),
 "sugar-predict": ("Sugar Predict", "ERP intelligence for cross-sell and churn alerts.", "/sugarai/sugar-predict"),
 "automate": ("SugarAI Automate", "Workflow and sales process automation.", "/sugarai/automate"),
 "ai-features": ("SugarAI AI Features", "Agentic and generative AI across the CRM.", "/sugarai/ai-features"),
 "smart-prompts": ("SugarAdvisors & Smart Prompts", "The next best action for every seller.", "/sugarai/smart-prompts"),
 "sugar-cube": ("Sugar Cube", "Ask your CRM anything, in plain language.", "/sugarai/sugar-cube"),
 "meeting-prep": ("AI Meeting Preparation", "Customer snapshots before every meeting.", "/sugarai/ai-meeting-preparation"),
 "connect-plus": ("Sugar Connect+", "AI summaries, email drafts and transcripts.", "/sugarai/sugar-connect"),
 "cross-sell": ("AI Cross-Sell & Upsell", "Alerts for the products customers should buy next.", "/sugarai/ai-cross-sell-upsell"),
 "churn": ("AI Churn Prediction", "Spot declining accounts early.", "/sugarai/ai-churn-prediction"),
 "lead-scoring": ("AI Lead & Account Scoring", "Focus on the leads most likely to convert.", "/sugarai/ai-lead-scoring"),
 "ai-campaigns": ("AI-Personalized Campaigns", "Campaigns tailored to every account.", "/sugarai/ai-personalized-marketing"),
 "from-salesforce": ("Salesforce to SugarAI", "Switch from Salesforce with your data intact.", "/sugarai/salesforce-migration"),
 "from-zoho": ("Zoho CRM to SugarAI", "Move from Zoho CRM to SugarAI.", "/sugarai/zoho-migration"),
 "from-hubspot": ("HubSpot to SugarAI", "Move from HubSpot to SugarAI.", "/sugarai/hubspot-migration"),
 "from-excel": ("Excel & Legacy to SugarAI", "Leave spreadsheets and old systems behind.", "/sugarai/excel-legacy-migration"),
 "erp-integration": ("SugarAI ERP Integration", "SAP, Oracle, Dynamics, Odoo and SYSPRO.", "/sugarai/erp-integration"),
 "m365-google": ("Microsoft 365 & Google Workspace", "Email, calendar and meetings in SugarAI.", "/sugarai/microsoft-365-google-workspace"),
 "b2b-crm": ("SugarAI B2B CRM", "A CRM built for complex B2B accounts.", "/sugarai/b2b-crm"),
 "custom-crm": ("Custom CRM Development", "A custom CRM built on SugarAI.", "/sugarai/custom-crm-development"),
 "secure-crm": ("Secure & Compliant CRM", "ISO 27001, SOC 2 and GDPR.", "/sugarai/secure-crm"),
 "account-mgmt": ("Account Management & Retention", "Grow and keep the accounts you have.", "/sugarai/account-management"),
 "forecasting": ("Sales Forecasting & Pipeline", "Forecasts built on real pipeline data.", "/sugarai/sales-forecasting"),
 "cpq": ("Quote-to-Cash / CPQ", "From quote to order to cash.", "/sugarai/quote-to-cash"),
 "buyers-guide": ("CRM Buyer's Guide", "Evaluate a CRM with confidence.", "/sugarai/crm-buyers-guide"),
 "tech-saas": ("Technology & SaaS", "SugarAI for technology and SaaS companies.", "/sugarai/technology-saas"),
 "ticketing": ("CRM Ticketing System", "Cases, SLAs and a portal in your CRM.", "/sugarai/crm-ticketing-system"),
}

def sec(h, *blocks):
    return {"h": h, "blocks": list(blocks)}

def _head(eb, h2, intro=None):
    return F(("Eyebrow", eb), ("H2", h2), *([("Intro", intro)] if intro else []))

def body(kind, name, eb, h2, intro, *rest):
    h = _head(eb, h2, intro)
    if kind == "cards":
        rows = [[str(i), a, b] for i, (a, b) in enumerate(rest[0], 1)]
        return sec(name, h, ("sub", "Cards (heading / copy):"), ("table", ["", "Heading", "Copy"], rows, [600, 3000, 6180]))
    if kind == "tags":
        return sec(name, h, ("table", ["Tag", "Heading", "Copy"], [list(r) for r in rest[0]], [1600, 3200, 4980]))
    if kind == "items":
        return sec(name, h, ("sub", "Points (heading / copy):"), ("items", list(rest[0])))
    if kind == "qa":
        hdr, rows = rest
        return sec(name, h, ("table", list(hdr), [list(r) for r in rows], [3600, 6180]))
    if kind == "table":
        hdr, rows = rest
        w = [9780 // len(hdr)] * len(hdr)
        return sec(name, h, ("table", list(hdr), [list(r) for r in rows], w))
    if kind == "process":
        rows = [[f"0{i} {a}", b, c, d] for i, (a, b, c, d) in enumerate(rest[0], 1)]
        return sec(name, h, ("sub", "Process (step / what happens / your team's role / deliverable):"),
                   ("table", ["Step", "What happens", "Your team's role", "Deliverable"], rows, [1900, 4000, 2100, 1780]))
    if kind == "pitfalls":
        return sec(name, h, ("table", ["Pitfall", "How we avoid it"], [list(r) for r in rest[0]], [4000, 5780]))
    raise ValueError(kind)

def page(slug, folder, file, doc_title, title, desc, url, primary, secondary, hero, why, sections,
         benefits, cta1, proven, related, cta2, faq):
    import stats_real
    if slug in stats_real.S:
        st, pv = stats_real.S[slug]
        why = (why[0], why[1], why[2], st)
        proven = pv
    eb, h1, intro, b1, b2, sh, ss, side = hero
    secs = [sec("Hero", F(("Eyebrow", eb), ("H1", h1), ("Intro paragraph", intro), ("Buttons", f"{b1} (primary) · {b2} (secondary)")),
                ("sub", "Hero side panel"), F(("Heading", sh), ("Sub-line", ss)),
                ("table", ["Item", "Copy"], [list(r) for r in side], [2475, 7305]))]
    web, wh2, wintro, stats = why
    secs.append(sec("Why SugarAI", _head(web, wh2, wintro), ("table", ["Figure", "Label", "Description"], [list(r) for r in stats], [1500, 3000, 5280])))
    before, after = sections
    secs += before
    bh2, bintro, bitems = benefits
    secs.append(sec("Benefits", _head("Benefits", bh2, bintro), ("sub", "Cards (heading / copy):"), ("items", list(bitems))))
    secs.append(sec("CTA", F(("Eyebrow", "Get started"), ("H2", cta1[0]), ("Body", cta1[1]), ("Button", cta1[2]))))
    secs += after
    if proven:
        secs.append(sec("Proven"))
        proven_all.PROVEN[slug] = (proven[0], proven[1], [list(r) for r in proven[2]])
    secs.append(sec("Related services", _head("Related", "Explore more SugarAI pages"), ("sub", "Link cards:"),
                    ("table", ["Card", "Copy", "Link to"], [list(REL[r]) for r in related], [2600, 4680, 2500])))
    secs.append(sec("CTA", F(("Eyebrow", "Get started"), ("H2", cta2[0]), ("Body", cta2[1]), ("Button", cta2[2]))))
    secs.append(sec("FAQ", _head("Common questions", faq[0]), ("faq", list(faq[1]))))
    for i, s in enumerate(secs, 1):
        s["h"] = f"{i}. {s['h']}"
    return {"file": file, "folder": folder, "slug": slug, "doc_title": doc_title,
            "meta": {"title": title, "description": desc, "url": url, "primary": primary, "secondary": secondary},
            "sections": secs}

PAGES = []          # filled by page modules in pages_new/
def register(p):
    PAGES[:] = [x for x in PAGES if x["slug"] != p["slug"]] + [p]
