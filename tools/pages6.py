"""Content for the remaining six SugarAI service pages, in the same block format as impl.py / migr.py."""

STATS_HAMT = [
    ["70%", "Shorter call wait times for a remote tech support provider"],
    ["70%", "Less manual paperwork for a financial services firm"],
    ["25%", "Higher sales rep productivity for an MRO distributor"],
    ["44%", "Above annual sales goal for Creative Foam, a manufacturer"],
]


def hero(eyebrow, h1, intro, buttons, side_h, side_sub, items):
    return {"h": "Hero", "blocks": [
        ("fields", [("Eyebrow", eyebrow), ("H1", h1), ("Intro paragraph", intro), ("Buttons", buttons)]),
        ("sub", "Hero side panel"),
        ("fields", [("Heading", side_h), ("Sub-line", side_sub)]),
        ("table", ["Item", "Copy"], items, [2475, 7305]),
    ]}


def sec(h, eyebrow, h2, intro=None, blocks=()):
    f = [("Eyebrow", eyebrow), ("H2", h2)] + ([("Intro", intro)] if intro else [])
    return {"h": h, "blocks": [("fields", f)] + list(blocks)}


def stats3(rows):
    return ("table", ["Figure", "Label", "Description"], rows, [1500, 3000, 5280])


def numbered(rows):
    return ("table", ["", "Heading", "Copy"], [[str(i + 1), a, b] for i, (a, b) in enumerate(rows)], [700, 2900, 6180])


def tagged(rows):
    return ("table", ["Tag", "Heading", "Copy"], rows, [2100, 2900, 4780])


def steps(rows):
    return ("table", ["Step", "What happens", "Deliverable"], [[f"0{i+1} {a}", b, c] for i, (a, b, c) in enumerate(rows)], [2500, 5100, 2180])


def cta(h2, body, button):
    return {"h": "CTA", "blocks": [("fields", [("Eyebrow", "Get started"), ("H2", h2), ("Body", body), ("Button", button)])]}


def proven(intro, rows=STATS_HAMT):
    return {"h": "Proven", "blocks": [
        ("fields", [("Eyebrow", "Proven"), ("H2", "Results from SugarAI projects"), ("Intro", intro)]),
        ("sub", "Stat row:"),
        ("table", ["Figure", "Label"], rows, [2475, 7305]),
    ]}


def related(rows):
    return {"h": "Related services", "blocks": [
        ("fields", [("Eyebrow", "Related services"), ("H2", "Explore more SugarAI services")]),
        ("sub", "Service link cards:"),
        ("table", ["Card", "Copy", "Link to"], rows, [2600, 4680, 2500]),
    ]}


def faq(h2, qa):
    return {"h": "FAQ", "blocks": [("fields", [("Eyebrow", "Common questions"), ("H2", h2)]), ("faq", qa)]}


def number(page):
    for i, s in enumerate(page["sections"], 1):
        s["h"] = f"{i}. {s['h']}"
    return page


R = {
 "impl": ["Implementation Services", "Configure SugarAI around how your teams sell.", "/sugarai/implementation"],
 "mig": ["CRM Migration", "Move from Salesforce, HubSpot, Zoho or Excel with history intact.", "/sugarai/migration"],
 "con": ["CRM Consulting", "Plan the right CRM, editions and roadmap.", "/sugarai/consulting"],
 "sup": ["Support & Managed Services", "Ongoing help and optimization after go-live.", "/sugarai/support"],
 "trn": ["Training & User Adoption", "Get every team using SugarAI daily.", "/sugarai/training"],
 "cus": ["Customization & Development", "Modules, fields and workflows built cleanly.", "/sugarai/customization"],
 "int": ["Integration Services", "Connect SugarAI to your ERP and business systems.", "/sugarai/integration"],
 "hc": ["CRM Health Check & Audit", "Find what to keep, fix or improve.", "/sugarai/health-check"],
}

# ---------------------------------------------------------------- Consulting
CONSULTING = number({
"file": "SugarAI CRM - Consulting.docx", "folder": "SugarAI Consulting", "slug": "consulting",
"doc_title": "SugarAI CRM - Consulting Sub-page",
"meta": {
  "title": "CRM Consultant in UAE | SugarAI CRM Consulting Services | HLB HAMT",
  "description": "Work with a CRM consultant in the UAE. HLB HAMT's SugarAI CRM consulting services cover CRM strategy, selection, process design, AI readiness and CRM advisory in the UAE.",
  "url": "/sugarai/consulting", "primary": "crm consultant in uae",
  "secondary": "crm consulting services, crm advisory in uae, SugarAI consulting, SugarCRM consultant, CRM strategy consulting, AI CRM consulting"},
"sections": [
 hero("Services · Consulting", "SugarAI CRM Consulting: Your CRM Consultant in UAE",
      "Before you buy, build or rebuild a CRM, get clear advice. As a CRM consultant in the UAE, HLB HAMT helps you decide what SugarAI should do, which editions you need, how it connects to your ERP and where AI will pay back first.",
      "Book a consultation (primary) · Talk to a CRM consultant (secondary)",
      "Advice from people who also deliver", "Recommendations grounded in real SugarAI projects.",
      [["Clear priorities", "Know what to build first and what can wait."],
       ["The right licences", "Editions matched to each team, not over-bought."],
       ["AI that pays back", "Use cases chosen where your data can support them."]]),
 sec("Why SugarAI", "Why CRM consulting", "The best CRM decisions are made before the build",
     "Choosing editions, designing processes and planning ERP integration early costs far less than changing them after go-live. With an AI CRM, these choices also decide how soon the AI gives useful guidance.",
     [stats3([["3", "Editions matched to your teams", "Standard+, Advanced+ and Premier+, so each team pays only for what it uses."],
              ["Up to 32%", "Lower cost of ownership", "Compared with a leading CRM platform for similar functionality."],
              ["3,000+", "Clients advised by HLB HAMT", "Across audit, tax, advisory and technology since 1999."]])]),
 sec("Questions we answer", "CRM advisory in UAE", "The questions our CRM consulting services answer",
     "Every engagement ends with decisions, not just a report.",
     [("table", ["Question", "What you receive"], [
        ["Which CRM fits how we grow?", "A requirements-based comparison of SugarAI and the alternatives."],
        ["Which editions do our teams need?", "An edition and licence plan for each team."],
        ["How should CRM and ERP work together?", "A target design showing which system owns which data."],
        ["Where will AI help first?", "A short list of AI use cases your data can support today."],
        ["What do we build first?", "A phased roadmap with scope, timeline and budget."],
     ], [4300, 5480])]),
 sec("What's included", "Our capabilities", "What our CRM consulting covers",
     "Use one service on its own or combine them into a full programme.",
     [("sub", "Six cards (heading / copy):"), numbered([
        ("CRM strategy and roadmap", "Business goals turned into CRM priorities, phases and a realistic budget."),
        ("Sales process design", "Pipeline stages, qualification rules and handoffs between marketing, sales and service."),
        ("Edition and licensing advice", "The right mix of Sugar Sell, Serve, Market and Predict for each team."),
        ("CRM and ERP design", "How orders, invoices and stock data reach sellers, and which system owns what."),
        ("AI readiness review", "Your data checked for what Smart Prompts and Sugar Predict need to work well."),
        ("KPI and reporting design", "The measures leaders need, defined once and built into dashboards."),
     ])]),
 sec("Our consulting approach", "How HLB HAMT works", "Our CRM consulting approach",
     "Short, focused engagements that end with a plan you can act on.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Listen", "Interviews with leaders and users, plus a review of your current tools and data.", "Current-state summary"),
        ("Assess", "Gaps, risks and quick wins measured against your goals.", "Findings and priorities"),
        ("Design", "Target processes, data model and CRM and ERP flows agreed with your teams.", "Solution outline"),
        ("Recommend", "Editions, AI use cases, phases and costs set out clearly.", "Recommendations report"),
        ("Plan the next step", "A ready-to-start implementation plan, or improvements to your current system.", "Phased roadmap"),
     ])]),
 sec("AI readiness", "AI readiness", "Is your business ready for an AI CRM?",
     "SugarAI's AI works best on complete, connected data. We check four things before you invest.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Account-centric data", "Can every order, activity and case be tied to the right account?"),
        ("ERP order history", "Is order and invoice data available for Sugar Predict to learn buying patterns?"),
        ("Complete records", "Are key fields filled in, or do sellers keep the real picture in spreadsheets?"),
        ("A clear sales process", "Do teams agree what good selling looks like, so the AI can guide it?"),
     ])]),
 cta("Get a second opinion before you commit", "Talk to a SugarAI consultant about your goals, systems and timeline.", "Book a consultation"),
 sec("What to look for", "CRM selection", "What to look for in a CRM for relationship-driven businesses",
     "Most CRM advice is written for fast, new-customer sales. If your revenue comes from existing accounts, check for these.",
     [("table", ["Capability", "Why it matters"], [
        ["Account-centric data model", "Revenue lives in accounts and hierarchies, not isolated deals."],
        ["Revenue intelligence", "Order trends, product mix and margin, without a separate BI tool."],
        ["Reorder and expansion signals", "Alerts when customers slow down or could buy more."],
        ["Embedded AI that recommends", "Guidance on what to do next, not just summaries of what happened."],
        ["Field-ready mobile", "Account managers work on the road, not at a desk."],
     ], [4000, 5780])]),
 proven("Outcomes from HLB HAMT projects and SugarAI customers."),
 related([R["impl"], R["mig"], R["hc"], R["trn"]]),
 cta("Plan your CRM with consultants who also deliver it.", "Talk to our CRM advisory team in Dubai.", "Talk to a CRM consultant"),
 faq("CRM consulting questions we are asked most.", [
    ("What does a CRM consultant do?", "A CRM consultant turns your business goals into CRM decisions: which processes to support, which editions to buy, how data should flow between systems and what to build first."),
    ("Why work with a CRM consultant in the UAE?", "Local advisers understand how businesses here sell, the role of ERP and the compliance questions that shape CRM design."),
    ("Do we need consulting if we already use SugarCRM?", "Often, yes. A consulting review shows what to simplify, what to automate and which SugarAI features are worth adopting."),
    ("Can you help us choose between SugarAI and other CRMs?", "Yes. We compare options against your requirements and costs, and tell you plainly where SugarAI fits."),
    ("Do you advise on SugarAI licensing?", "Yes. We recommend the editions and add-ons each team needs, so you avoid over-buying."),
    ("Is consulting separate from implementation?", "It can be. Some clients use consulting on its own; others continue into implementation with the same team."),
    ("How long does a consulting engagement take?", "It depends on the number of teams and systems involved. We agree the scope and timeline before work starts."),
 ]),
]})

# ---------------------------------------------------------------- Support
SUPPORT = number({
"file": "SugarAI CRM - Support & Managed Services.docx", "folder": "SugarAI Support", "slug": "support",
"doc_title": "SugarAI CRM - Support & Managed Services Sub-page",
"meta": {
  "title": "CRM Managed Services in Dubai, UAE | SugarAI | HLB HAMT",
  "description": "CRM managed services for SugarAI from HLB HAMT: CRM support services, CRM optimization and enterprise CRM support in Dubai and the UAE, with a named contact.",
  "url": "/sugarai/support", "primary": "crm managed services",
  "secondary": "CRM optimization, crm support services, enterprise CRM support in dubai, SugarAI support, SugarCRM support"},
"sections": [
 hero("Services · Support & Managed Services", "CRM Managed Services for SugarAI",
      "Keep SugarAI running well and improving after go-live, whether HLB HAMT implemented it or another partner did. HLB HAMT provides CRM managed services and CRM support services from Dubai, with a named contact who knows your system, ongoing CRM optimization and help adopting each new SugarAI release.",
      "Plan your CRM support (primary) · Request a support review (secondary)",
      "Support that knows your system", "People who understand your setup, not a ticket queue.",
      [["A named contact", "One point of contact who knows your configuration."],
       ["Continuous optimization", "Regular reviews keep the CRM fast, clean and useful."],
       ["AI that stays relevant", "Recommendations keep pace as your business changes."]]),
 sec("Why SugarAI", "Why managed services", "Go-live is the start, not the finish",
     "After launch, new people, products and processes arrive, and SugarAI keeps releasing improvements. Managed services keep your CRM aligned with how you work, so adoption and data quality keep improving.",
     [stats3([["1", "Named contact for your CRM", "One person who knows your setup handles every request."],
              ["100%", "Of SugarAI releases reviewed", "New features are checked against your setup before your users see them."],
              ["25+", "Years serving UAE businesses", "HLB HAMT has supported companies across the UAE since 1999."]])]),
 sec("What's included", "Scope", "What our CRM managed services cover",
     "One team handles day-to-day support and continuous improvement.",
     [("sub", "Six cards (heading / copy):"), numbered([
        ("Helpdesk for users and admins", "Questions answered and issues fixed by people who know your system."),
        ("Users, roles and access", "New starters, leavers and permission changes handled correctly."),
        ("Changes and enhancements", "New fields, workflows, layouts and reports as your processes evolve."),
        ("SugarAI release adoption", "New releases reviewed, tested and switched on when they help."),
        ("Integration monitoring", "ERP, email and other connections checked so data keeps flowing."),
        ("Reports and dashboards", "Reports kept accurate as products, teams and targets change."),
     ])]),
 sec("CRM optimization", "CRM optimization", "Continuous CRM optimization",
     "Support isn't only fixing problems. We look for ways to make SugarAI more useful every month.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Performance and data reviews", "Duplicates, empty fields and slow areas found and fixed."),
        ("Workflow tuning", "Automations simplified or extended as processes change."),
        ("Adoption tracking", "Active users and feature use reviewed, with help for teams that fall behind."),
        ("AI tuning", "Smart Prompts and recommendations reviewed with managers so they stay relevant."),
     ])]),
 sec("How support works", "How HLB HAMT works", "How our CRM support services work",
     "A clear routine, so you always know what is happening and what comes next.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Onboard", "We review your system, document how it is set up and agree contacts.", "System handover document"),
        ("Agree priorities", "Response times, change process and priorities agreed with you.", "Support plan"),
        ("Resolve and improve", "Issues fixed and agreed changes delivered each month.", "Resolved tickets and change log"),
        ("Review", "Regular service reviews covering usage, adoption and open items.", "Service review report"),
        ("Plan ahead", "Upcoming releases and improvements planned together.", "Improvement roadmap"),
     ])]),
 sec("Keeping AI useful", "AI support", "Keeping SugarAI's AI useful after go-live",
     "AI guidance depends on current data. We keep it that way.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Data feeds monitored", "ERP, email and meeting data checked so the AI sees the latest activity."),
        ("Recommendation reviews", "Managers check Smart Prompts and Predict recommendations against real accounts."),
        ("Usage insights", "We see which teams use Sugar Cube and Smart Prompts, and coach the rest."),
        ("New AI features", "AI improvements in new SugarAI releases tested and introduced to users."),
     ])]),
 cta("Make your SugarAI better every month", "Tell us about your system and what needs attention.", "Plan your CRM support"),
 sec("Signs you need support", "When to call us", "Signs your CRM needs managed support",
     None,
     [("table", ["What you notice", "How we help"], [
        ["Sellers drifting back to spreadsheets", "An adoption review, refresher training and simpler screens."],
        ["Reports leaders question", "Data clean-up and rebuilt dashboards they can trust."],
        ["Slow screens or failed integrations", "Performance tuning and integration monitoring."],
        ["Releases skipped for years", "A release plan so you benefit from new features."],
        ["One admin who knows everything", "Documentation and shared support, so knowledge isn't lost."],
     ], [4300, 5480])]),
 proven("Outcomes from SugarAI systems HLB HAMT has built and supported."),
 related([R["hc"], R["trn"], R["cus"], R["int"]]),
 cta("Get enterprise CRM support in Dubai from a team that knows SugarAI.", "Talk to our support team about a plan that fits.", "Talk to our support team"),
 faq("CRM support questions we are asked most.", [
    ("What are CRM managed services?", "Ongoing support and improvement for your CRM: user help, fixes, changes, release adoption, monitoring and regular optimization reviews."),
    ("Do you support SugarAI systems you didn't implement?", "Yes. We start with a review and handover document, so we understand your setup before taking over."),
    ("How quickly do you respond?", "Response times are agreed in your support plan, based on priority and business hours in the UAE."),
    ("Do you handle SugarAI releases and upgrades?", "Yes. We review each release, test it against your setup and help users adopt what's new."),
    ("Can you make changes as well as fix issues?", "Yes. Agreed enhancements such as new fields, workflows and reports are part of managed services."),
    ("What is CRM optimization?", "Regular reviews of data quality, performance, workflows and adoption, with improvements made each month."),
    ("Do you provide enterprise CRM support in Dubai?", "Yes. Our SugarAI team is based in Dubai and supports businesses across the UAE."),
 ]),
]})

# ---------------------------------------------------------------- Training
TRAINING = number({
"file": "SugarAI CRM - Training & User Adoption.docx", "folder": "SugarAI Training", "slug": "training",
"doc_title": "SugarAI CRM - Training & User Adoption Sub-page",
"meta": {
  "title": "CRM Training in UAE | SugarAI Training | HLB HAMT",
  "description": "CRM training in the UAE for SugarAI. HLB HAMT trains sellers, managers and admins, including how to work with AI, so every team adopts the CRM.",
  "url": "/sugarai/training", "primary": "crm training in uae",
  "secondary": "sugarai training, SugarCRM training, CRM user adoption, CRM admin training"},
"sections": [
 hero("Services · Training & User Adoption", "CRM Training in UAE: SugarAI Training & User Adoption",
      "A CRM only pays back when people use it. HLB HAMT's CRM training in the UAE gives sellers, managers and admins the confidence to use SugarAI every day, including how to act on its AI guidance.",
      "Plan your training (primary) · Talk to our team (secondary)",
      "Training that sticks", "Role-based, hands-on and built around your own data.",
      [["Role-based", "Sellers, managers and admins learn what they need."],
       ["AI in daily work", "Smart Prompts and Sugar Cube practised on real scenarios."],
       ["Adoption tracked", "We measure usage and support every team."]]),
 sec("Why SugarAI", "Why training matters", "Adoption decides what your CRM is worth",
     "When every team uses the CRM, you see the whole business. Good SugarAI training turns a system people must use into one they want to use.",
     [stats3([["4", "Roles trained separately", "Sellers, managers, admins, and marketing and service teams."],
              ["6", "Ways to learn", "Live sessions, workshops, self-paced courses, guides, videos and champions."],
              ["3", "Places to train", "On site, at our offices or online, for groups or individuals."]])]),
 sec("Training by role", "Training by role", "SugarAI training for every role",
     "Each group learns the parts of SugarAI that matter to their work.",
     [("sub", "Four cards (tag / heading / copy):"), tagged([
        ["Sellers", "Sell with AI guidance", "Daily priorities from Smart Prompts, account questions in Sugar Cube, meeting preparation and mobile notes."],
        ["Managers", "Coach on real data", "Pipelines, forecasts and dashboards, and spotting where deals stall."],
        ["Admins", "Run SugarAI confidently", "Users, roles, fields, workflows with Automate and data imports."],
        ["Marketing and service", "Work from one record", "Campaigns in Sugar Market and cases in Sugar Serve, linked to accounts."],
     ])]),
 sec("Training formats", "Training formats", "Ways your team can learn",
     "People learn differently, so we combine formats.",
     [("sub", "Six cards (heading / copy):"), numbered([
        ("Live sessions", "Instructor-led training on site or online."),
        ("Hands-on workshops", "Practice on your own configuration and sample data."),
        ("Self-paced learning", "Sugar University courses and SugarClub resources."),
        ("Written guides", "Short how-to guides for your processes."),
        ("Short videos", "Quick refreshers people can watch when needed."),
        ("Champions", "Trained colleagues who support their teams day to day."),
     ])]),
 sec("Our training process", "How HLB HAMT works", "Our CRM training process",
     "Training is planned with your rollout, not added at the end.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Plan", "We map who needs to learn what, by role and team.", "Training plan"),
        ("Prepare", "Materials built around your configuration, data and processes.", "Guides and exercises"),
        ("Train", "Role-based sessions before go-live, with hands-on practice.", "Trained users"),
        ("Support", "Help through the first weeks, plus champions in each team.", "Q&A sessions"),
        ("Measure", "Adoption and outcomes reviewed, with refresher sessions where needed.", "Adoption report"),
     ])]),
 sec("Working with AI", "AI training", "Training people to work with AI",
     "SugarAI's AI is most useful when sellers know how to act on it.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Act on Smart Prompts", "Turn daily recommendations into calls, emails and meetings."),
        ("Ask Sugar Cube", "Get answers about accounts and pipeline in plain language."),
        ("Prepare meetings in minutes", "Use AI summaries and suggested talking points before each visit."),
        ("Capture on the go", "Log photos and voice notes with Mobile Smart Notes."),
     ])]),
 cta("Give your team the confidence to use SugarAI daily", "Tell us your teams and timeline, and we'll plan the training.", "Plan your training"),
 sec("Measuring adoption", "Measuring success", "How we measure adoption and results",
     "Login counts aren't enough. We track adoption and the business outcomes it should drive.",
     [("table", ["Adoption measures", "Business outcomes"], [
        ["Active users", "Shorter sales cycles"],
        ["Engagement levels", "Better forecast accuracy"],
        ["Use of AI features", "Higher win rates"],
        ["Data completeness", "Customer retention and account growth"],
        ["Time to first deal for new sellers", "New sellers productive sooner"],
     ], [4890, 4890])]),
 proven("Outcomes from HLB HAMT projects and SugarAI customers."),
 related([R["impl"], R["sup"], R["hc"], R["cus"]]),
 cta("Turn SugarAI into the tool your team relies on.", "Talk to our training team in Dubai.", "Talk to our team"),
 faq("SugarAI training questions we are asked most.", [
    ("Is training included in implementation?", "Yes. Every implementation includes role-based training for users, managers and admins."),
    ("Can you train teams already using SugarCRM?", "Yes. We run refresher and new-feature training for existing systems, including the AI features."),
    ("Do you offer CRM training in the UAE on site?", "Training can be delivered on site, at our offices or online, depending on your teams."),
    ("Do you train system administrators?", "Yes. Admin training covers users and roles, fields, layouts, workflows and data imports."),
    ("How do you train people on the AI features?", "With real scenarios: acting on Smart Prompts, asking Sugar Cube questions and preparing meetings with AI summaries."),
    ("What materials do we keep?", "Guides and exercises built around your system, plus access to Sugar University and SugarClub resources."),
    ("How do you know training worked?", "We track adoption measures such as active users and AI feature use, and agree outcome measures with you."),
 ]),
]})

# ---------------------------------------------------------------- Customization
CUSTOM = number({
"file": "SugarAI CRM - Customization & Development.docx", "folder": "SugarAI Customization", "slug": "customization",
"doc_title": "SugarAI CRM - Customization & Development Sub-page",
"meta": {
  "title": "CRM Customization Services in UAE | SugarAI | HLB HAMT",
  "description": "CRM customization services for SugarAI. HLB HAMT is your CRM customization partner for CRM development in the UAE, built to stay upgrade-safe.",
  "url": "/sugarai/customization", "primary": "crm customization services",
  "secondary": "crm customization in uae, crm customization partner, crm development in uae, SugarCRM customization, SugarAI development"},
"sections": [
 hero("Services · Customization & Development", "CRM Customization Services for SugarAI",
      "SugarAI fits most processes out of the box. When yours needs more, HLB HAMT's CRM customization services add the modules, fields, workflows and integrations you need, built cleanly so upgrades and the AI keep working.",
      "Discuss your requirements (primary) · Talk to a developer (secondary)",
      "Customized, not complicated", "Configure first. Code only where it adds value.",
      [["No-code first", "Admin tools and Automate before custom code."],
       ["Upgrade-safe", "Built so new SugarAI releases arrive without rework."],
       ["Documented", "Every change recorded, so your team can maintain it."]]),
 sec("Why SugarAI", "Why customization", "The right customization makes SugarAI fit your business",
     "Every business has processes that set it apart. Good customization supports them; too much makes a system hard to use and upgrade. As your CRM customization partner, we find the balance.",
     [stats3([["3", "Ways to tailor SugarAI", "Configure, extend or build, always starting with the simplest."],
              ["6", "Areas we customize", "Modules, layouts, workflows, quotes, dashboards and industry data."],
              ["Hundreds", "Ready-made add-ons", "Available in the Sugar Marketplace, often before anything needs building."]])]),
 sec("Configure, extend or build", "Our approach", "Configure, extend or build",
     "We always start with the simplest option that meets the need.",
     [("sub", "Three cards (tag / heading / copy):"), tagged([
        ["Configure", "No-code changes", "Fields, layouts, dashboards and workflows using SugarAI's admin tools and Automate."],
        ["Extend", "Add-ons and integrations", "Proven Sugar Marketplace add-ons and REST API connections to your other systems."],
        ["Build", "Custom development", "New modules and logic, with specifications, test environments and training."],
     ])]),
 sec("What we customize", "Scope", "What we customize in SugarAI",
     "Common requests from businesses in the UAE and GCC.",
     [("sub", "Six cards (heading / copy):"), numbered([
        ("Custom modules", "New record types for partners, assets, contracts, loans or surveys."),
        ("Fields and layouts", "Screens arranged around how each team works."),
        ("Workflows and approvals", "Approval chains, assignments and alerts built with SugarAI Automate."),
        ("Quotes and product catalogues", "Complex products, price lists and multi-line quotes."),
        ("Dashboards and reports", "Role-based views leaders and sellers actually use."),
        ("Industry data", "Financial accounts, product hierarchies and other sector-specific data."),
     ])]),
 sec("Our development process", "How HLB HAMT works", "Our CRM development process",
     "Every change follows the same controlled path, from request to release.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Understand", "We document the business need and check whether configuration or an add-on can meet it.", "Requirement note"),
        ("Design", "The solution, data and screens agreed before anything is built.", "Signed-off specification"),
        ("Build", "Development in a separate test environment, in short sprints.", "Working build"),
        ("Test", "Your users test real scenarios before anything reaches production.", "Test sign-off"),
        ("Release and train", "Deployment, documentation and a short training session.", "Live change and guide"),
     ])]),
 sec("Customized without breaking the AI", "AI-aware development", "Customized without breaking the AI",
     "SugarAI's AI relies on clean, connected core records. We customize around them.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Core records kept standard", "Accounts, contacts and opportunities stay clean, so AI features work as designed."),
        ("Data linked to accounts", "New data is tied to the right account, so it appears in account context."),
        ("Automate before code", "Workflows built with Automate are easier to maintain and upgrade."),
        ("Release-ready", "Upgrade-safe changes mean new SugarAI features, including AI, arrive without rework."),
     ])]),
 cta("Make SugarAI work exactly the way you do", "Share your requirement and we'll suggest the simplest way to deliver it.", "Discuss your requirements"),
 sec("Pitfalls we avoid", "Lessons learned", "Common customization pitfalls, and how we avoid them",
     None,
     [("table", ["Pitfall", "How we avoid it"], [
        ["Over-customizing", "We use standard features first and customize only where it adds value."],
        ["Copying old processes", "We improve the process before building it."],
        ["Code where configuration would do", "Admin tools and Automate come first."],
        ["Undocumented changes", "Every change is specified, tested and documented."],
     ], [4000, 5780])]),
 proven("Outcomes from SugarAI projects with custom modules and workflows."),
 related([R["impl"], R["int"], R["sup"], R["hc"]]),
 cta("Work with a CRM customization partner in the UAE.", "Talk to our SugarAI development team in Dubai.", "Talk to a developer"),
 faq("CRM customization questions we are asked most.", [
    ("What can be customized in SugarAI?", "Modules, fields, layouts, workflows, approvals, quotes, dashboards, reports and integrations, through configuration or development."),
    ("Will customizations affect upgrades?", "Not when they're built properly. We keep changes upgrade-safe, so new SugarAI releases arrive without rework."),
    ("Do you build custom modules?", "Yes. We've built partner, survey and loan management modules, among others."),
    ("Can you customize an existing SugarCRM system?", "Yes. We start by reviewing what's already there, then build on it or simplify it."),
    ("Can our admins make changes later?", "Yes. Most configuration uses no-code tools, and we train your admins to use them."),
    ("Are there ready-made add-ons?", "Yes. The Sugar Marketplace has hundreds of add-ons, and we check them before building anything new."),
    ("Can custom workflows automate approvals and notifications?", "Yes. SugarAI Automate handles approvals, notifications, task assignments and escalations, usually without custom code."),
    ("Do you provide CRM development in the UAE?", "Yes. Our SugarAI developers are based in Dubai and work with clients across the UAE."),
 ]),
]})

# ---------------------------------------------------------------- Integration
INTEGRATION = number({
"file": "SugarAI CRM - Integration Services.docx", "folder": "SugarAI Integration", "slug": "integration",
"doc_title": "SugarAI CRM - Integration Services Sub-page",
"meta": {
  "title": "CRM Integration Services in UAE | SugarAI ERP Integration | HLB HAMT",
  "description": "CRM integration services for SugarAI. HLB HAMT connects SugarAI to SAP, Sage, Microsoft and other ERPs, email and business systems. Learn each type of CRM integration.",
  "url": "/sugarai/integration", "primary": "crm integration services",
  "secondary": "type of crm integration, enterprise crm implementation, SugarAI ERP integration, CRM ERP integration UAE, SugarCRM integration"},
"sections": [
 hero("Services · Integration", "CRM Integration Services for SugarAI",
      "Connect SugarAI to your ERP, email and business systems so sellers see orders, invoices and conversations in one place. HLB HAMT, an Elite SugarAI partner and SAP and Sage partner, provides CRM integration services across the UAE.",
      "Plan your integration (primary) · Talk to an integration specialist (secondary)",
      "One customer picture", "CRM, ERP and conversations connected.",
      [["ERP data in the CRM", "Orders, invoices and stock where sellers work."],
       ["Email and meetings", "Outlook, Gmail, Zoom and Teams linked to accounts."],
       ["AI that sees everything", "Connected data powers Smart Prompts and Sugar Predict."]]),
 sec("Why SugarAI", "Why integration matters", "Your ERP knows your customers. Your sellers should too.",
     "Order history, buying patterns and invoices live in the ERP. Integration brings them into SugarAI, where the AI turns them into next steps.",
     [stats3([["180+", "Ready-built ERP connectors", "Including SAP, Sage, Microsoft Business Central, Epicor and SYSPRO."],
              ["90%+", "SugarAI customers with ERP integration", "Connecting ERP is standard practice with SugarAI."],
              ["4,000+", "Companies on SugarAI", "Across 120+ countries, most with ERP data connected."]])]),
 sec("Types of CRM integration", "Integration options", "Each type of CRM integration explained",
     "The right method depends on your systems, data volumes and how fresh the data must be.",
     [("table", ["Type", "How it works", "Best for"], [
        ["Ready-built connectors", "Pre-built links between SugarAI and common ERPs and tools.", "Fast, proven ERP and email connections"],
        ["Marketplace add-ons", "Tested add-ons from the Sugar Marketplace.", "Common needs like e-signature or prospecting data"],
        ["REST API integration", "Custom connections built on SugarAI's open APIs.", "In-house or specialist systems"],
        ["Scheduled data loads", "Regular file exports, for example nightly order data.", "Large volumes that don't need real-time sync"],
     ], [2600, 4180, 3000]),
      ("note_line", "Every integration is also set as one-way or two-way, depending on which system owns the data.")]),
 sec("Systems we integrate", "Scope", "Systems we connect to SugarAI",
     None,
     [("sub", "Six cards (heading / copy):"), numbered([
        ("ERP", "SAP, Sage, Microsoft Dynamics 365 Business Central, Epicor, NetSuite and SYSPRO."),
        ("Email and calendar", "Outlook and Gmail, with emails and meetings linked to accounts."),
        ("Meetings", "Zoom and Teams transcripts saved to the CRM with Sugar Connect+."),
        ("Documents and e-signature", "SharePoint, Dropbox and DocuSign."),
        ("Prospecting data", "LinkedIn Sales Navigator and ZoomInfo."),
        ("Reporting", "Power BI dashboards built on CRM and ERP data."),
     ])]),
 sec("Our integration process", "How HLB HAMT works", "Our CRM integration process",
     "Integration planned as part of any enterprise CRM implementation, not added at the end.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Discover", "We map your systems, data and which one owns each record.", "Integration map"),
        ("Design", "Fields, sync direction, frequency and error handling agreed.", "Integration specification"),
        ("Build", "Connector, add-on or API integration configured in a test environment.", "Working integration"),
        ("Test", "End-to-end tests with real volumes and edge cases.", "Test sign-off"),
        ("Go live and monitor", "Launch, then monitoring so data keeps flowing.", "Live integration and run guide"),
     ])]),
 sec("Integration for AI", "AI-ready integration", "Integration that feeds SugarAI's AI",
     "SugarAI's AI is only as good as the data it can see. Integration gives it the full picture.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Order history for Sugar Predict", "Cross-sell and churn signals from real purchases, ready in under a week from an ERP data export."),
        ("Invoices and credit status", "Account context sellers need before every call."),
        ("Emails and transcripts", "Conversations Sugar Cube can summarise for any account."),
        ("One record for Smart Prompts", "Connected data lets the AI spot what changed and suggest what to do."),
     ])]),
 cta("Bring your ERP data into SugarAI", "Tell us your ERP and systems, and we'll recommend the right integration.", "Plan your integration"),
 sec("Questions to ask", "Choosing a partner", "Questions to ask any integration partner",
     "For an enterprise CRM implementation, ask these before you commit.",
     [("table", ["Question", "Why it matters"], [
        ["Which ERP systems and versions are supported?", "Confirms the connector fits what you run."],
        ["What can sellers do with the ERP data?", "Data is only useful if it drives action."],
        ["What is already built and tested?", "Separates ready capabilities from custom work."],
        ["Who handles upgrades and troubleshooting?", "Avoids gaps between vendors."],
        ["What is the total cost and time to value?", "Sets clear expectations from the start."],
     ], [4300, 5480])]),
 proven("Outcomes from SugarAI customers and HLB HAMT integration projects.", [
    ["40%", "More revenue from existing customers for Country Fare, using Sugar Predict on ERP data"],
    ["21%", "Overall company growth for Country Fare"],
    ["70%", "Less manual paperwork for a financial services firm, with SugarCRM and automation"],
    ["25%", "Higher sales rep productivity for an MRO distributor"],
 ]),
 related([R["impl"], R["mig"], R["cus"], R["sup"]]),
 cta("Connect SugarAI to the systems you already run.", "Talk to our integration team in Dubai.", "Talk to an integration specialist"),
 faq("CRM integration questions we are asked most.", [
    ("What are CRM integration services?", "Connecting your CRM to other systems, such as ERP, email and documents, so data flows between them without re-keying."),
    ("What types of CRM integration are there?", "Ready-built connectors, marketplace add-ons, REST API integrations and scheduled data loads, each set up one-way or two-way."),
    ("Can SugarAI integrate with our ERP?", "Very likely. SugarAI has 180+ ready-built ERP connectors, and its open APIs cover most other systems."),
    ("Should our integration be one-way or two-way?", "It depends on which system owns each record. We decide this with you during design."),
    ("How long does an ERP integration take?", "It depends on the ERP and scope. Sugar Predict can be ready in under a week from an ERP data export."),
    ("Can you help with e-invoicing?", "HAMT is an MOF-accredited e-invoicing service provider in the UAE, so CRM, ERP and e-invoicing questions sit with one team."),
    ("Will integrations keep working after upgrades?", "We build on supported connectors and APIs, and test integrations when new SugarAI releases arrive."),
 ]),
]})

# ---------------------------------------------------------------- Health check
HEALTH = number({
"file": "SugarAI CRM - Health Check & Audit.docx", "folder": "SugarAI Health Check", "slug": "health-check",
"doc_title": "SugarAI CRM - Health Check & Audit Sub-page",
"meta": {
  "title": "CRM Audit Services & CRM Assessment in UAE | SugarAI | HLB HAMT",
  "description": "CRM audit services and CRM assessment in the UAE. HLB HAMT reviews your SugarAI or SugarCRM system, data and adoption, with a prioritised plan. Includes CRM implementation assessment.",
  "url": "/sugarai/health-check", "primary": "crm audit services, crm assessment",
  "secondary": "crm audit in uae, CRM Implementation Assessment, SugarAI CRM Assessment, SugarCRM health check"},
"sections": [
 hero("Services · Health Check & Audit", "CRM Audit Services and CRM Assessment",
      "Find out what's working, what isn't and what to fix first. HLB HAMT's CRM audit services review your SugarAI or SugarCRM system, data and adoption, with prioritised recommendations. Planning a new CRM? A SugarAI CRM assessment shows whether you're ready.",
      "Request a CRM audit (primary) · Talk to our team (secondary)",
      "An independent view from auditors and CRM experts", "Findings based on your data, not opinions.",
      [["Audit roots", "Part of HLB HAMT, an audit and advisory firm since 1999."],
       ["Evidence-based", "Findings drawn from your system, data and users."],
       ["A clear plan", "Recommendations ranked by impact and effort."]]),
 sec("Why SugarAI", "Why audit your CRM", "A CRM audit turns doubts into a plan",
     "Most CRMs drift over time. A structured review shows where data, processes and adoption have slipped, and what will make the biggest difference.",
     [stats3([["76%", "Data quality we help you restore", "CRM users who see gaps in their CRM data."],
              ["48%", "Adoption we help you raise", "Sales reps who use their CRM consistently today."],
              ["Since 1999", "Audit and advisory experience", "HLB HAMT has audited and advised businesses in the region for over 25 years."]])]),
 sec("Our CRM reviews", "Choose your review", "Two ways to review your CRM",
     "Pick the review that matches where you are.",
     [("sub", "Two cards (tag / heading / copy):"), tagged([
        ["CRM audit", "For systems already live", "A health check of your SugarAI or SugarCRM system: configuration, data, adoption, integrations and security."],
        ["CRM assessment", "Before or during a rollout", "A CRM implementation assessment of your readiness, requirements and fit with SugarAI, including AI readiness."],
     ])]),
 sec("What we review", "Scope", "What a CRM audit covers",
     None,
     [("sub", "Six cards (heading / copy):"), numbered([
        ("Configuration", "Modules, fields, layouts and customizations, and whether they still fit."),
        ("Data quality", "Duplicates, empty fields and outdated records."),
        ("Adoption and usage", "Who uses SugarAI, how often and which features."),
        ("Processes and automation", "Workflows that help, slow people down or are missing."),
        ("Integrations", "ERP, email and other connections, and the data they carry."),
        ("Security and access", "Roles, teams and permissions, checked against how you work."),
     ])]),
 sec("Our audit process", "How HLB HAMT works", "Our CRM audit process",
     "A structured review with a clear report at the end.",
     [("sub", "Five-step process (step / what happens / deliverable):"), steps([
        ("Kick-off", "We agree goals, scope and the people to speak to, and get read-only access.", "Audit plan"),
        ("System review", "Configuration, data, integrations and security examined.", "Technical findings"),
        ("User interviews", "Short conversations with sellers, managers and admins.", "User feedback summary"),
        ("Analysis", "Findings ranked by business impact and effort to fix.", "Prioritised findings"),
        ("Report and roadmap", "A walkthrough of results and recommended next steps.", "Audit report and roadmap"),
     ])]),
 sec("AI readiness", "SugarAI CRM assessment", "Is your CRM ready for AI?",
     "Every audit includes an AI readiness check, so you know what SugarAI's AI can do with your data.",
     [("sub", "Four points (heading / copy):"), ("items", [
        ("Data completeness", "Are accounts, orders and activities complete enough for useful recommendations?"),
        ("ERP signals", "Is order history connected, so Sugar Predict can spot buying changes?"),
        ("Edition fit", "Core AI features come with Advanced+ and Premier+. We check what you license."),
        ("Adoption baseline", "AI guidance only helps if sellers log in. We measure where you start."),
     ])]),
 cta("Get a clear view of your CRM", "Tell us about your system and we'll scope the review.", "Request a CRM audit"),
 sec("Signs you need an audit", "When to review", "Signs your CRM needs an audit",
     None,
     [("table", ["What you notice", "What the audit looks at"], [
        ["Forecasts need a 'confidence buffer'", "Pipeline data quality and stage rules."],
        ["Sellers keep spreadsheets on the side", "Adoption, screens and missing features."],
        ["Lost customers are noticed too late", "Account signals and ERP connections."],
        ["Every change becomes an IT project", "Customizations and how they are maintained."],
        ["Nobody can say what the CRM returns", "KPIs, dashboards and reporting."],
     ], [4300, 5480])]),
 proven("Outcomes from SugarAI projects HLB HAMT has delivered."),
 related([R["sup"], R["con"], R["cus"], R["trn"]]),
 cta("Turn your CRM audit into results.", "Talk to our CRM audit team in Dubai.", "Talk to our team"),
 faq("CRM audit and assessment questions we are asked most.", [
    ("What is a CRM audit?", "A structured review of your CRM's configuration, data, adoption, integrations and security, with prioritised recommendations."),
    ("What's the difference between a CRM audit and a CRM assessment?", "An audit reviews a live system. An assessment checks readiness and fit before or during an implementation."),
    ("Do you audit systems implemented by others?", "Yes. We review SugarAI and SugarCRM systems whoever implemented them."),
    ("What do we receive?", "An audit report with findings ranked by impact and effort, plus a recommended roadmap."),
    ("Will you need access to our system?", "Read-only access is usually enough, agreed at kick-off."),
    ("Can you fix the issues you find?", "Yes. Our support, customization and training teams can act on the recommendations."),
    ("Do you offer CRM audit in the UAE on site?", "Interviews and workshops can take place on site, at our offices or online."),
 ]),
]})

PAGES = [CONSULTING, SUPPORT, TRAINING, CUSTOM, INTEGRATION, HEALTH]
