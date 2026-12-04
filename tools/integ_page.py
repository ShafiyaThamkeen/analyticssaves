"""Integration page, rewritten to cover sugarai.com/implementation/integrations and the HAMT Infotech CRM integration page."""

F = lambda *kv: ("fields", list(kv))


def sec(h, *blocks):
    return {"h": h, "blocks": list(blocks)}


def sections():
    return [
     sec("Hero",
        F(("Eyebrow", "Services · Integration"), ("H1", "CRM Integration Services for SugarAI"),
          ("Intro paragraph", "Connect SugarAI to your ERP, accounting, email, marketing and custom business systems, so every team sees orders, invoices and conversations in one place. HLB HAMT, an Elite SugarAI partner and SAP and Sage partner, provides secure, scalable CRM integration services across the UAE."),
          ("Buttons", "Plan your integration (primary) · Talk to an integration specialist (secondary)")),
        ("sub", "Hero side panel"),
        F(("Heading", "Every system, one SugarAI"), ("Sub-line", "ERP, accounting, email and custom apps connected.")),
        ("table", ["Item", "Copy"], [
            ["ERP and accounting sync", "Orders, invoices, stock and payments, one-way or two-way."],
            ["Connectors, APIs and middleware", "The right method for each system, real-time or scheduled."],
            ["Secure, monitored data flow", "Errors logged and retried, so every record stays accurate."]], [2475, 7305])),
     sec("Why SugarAI",
        F(("Eyebrow", "Why integration matters"), ("H2", "Your ERP knows your customers. Your sellers should too."),
          ("Intro", "Customer data, invoices, communication logs and marketing activity should flow between systems without re-keying. Integration brings them into SugarAI, where the AI turns them into next steps.")),
        ("table", ["Figure", "Label", "Description"], [
            ["90%+", "SugarAI customers connect their ERP", "Connecting ERP is standard practice with SugarAI."],
            ["5", "Ways to integrate", "Connectors, add-ons, REST APIs, webhooks and scheduled loads."],
            ["11", "Types of system connected", "From ERP and accounting to portals and custom apps."]], [1500, 3000, 5280])),
     sec("Types of CRM integration",
        F(("Eyebrow", "Integration options"), ("H2", "Each type of CRM integration explained"),
          ("Intro", "The right method depends on your systems, data volumes and how fresh the data must be.")),
        ("table", ["Type", "How it works", "Best for"], [
            ["Ready-built connectors", "Pre-built links to ERPs such as Epicor, NetSuite, Sage and SYSPRO, plus Office, SharePoint, Dropbox and DocuSign.", "Fast, proven connections"],
            ["Marketplace add-ons", "Hundreds of tested add-ons in Sugar Marketplace, such as LinkedIn Sales Navigator, meeting platforms and portals.", "Prospecting, meetings and portals"],
            ["REST API integration", "Custom connections on SugarAI's open REST APIs, backed by the DevClub developer community.", "In-house apps, portals and databases"],
            ["Webhooks and middleware", "Event-driven updates, or an integration platform linking several systems.", "Multi-system, real-time flows"],
            ["Scheduled data loads", "Regular file exports, such as nightly order data.", "Large volumes that don't need real-time sync"]], [2600, 4180, 3000]),
        ("para", "Every integration is set as one-way or two-way, real-time or scheduled, depending on which system owns the data.")),
     sec("Systems we integrate",
        F(("Eyebrow", "What we integrate"), ("H2", "Systems we connect to SugarAI"),
          ("Intro", "A connected setup where data flows accurately between departments and systems.")),
        ("table", ["System", "Examples"], [
            ["ERP", "SAP, Oracle, NetSuite, Microsoft Dynamics 365, Sage, Epicor and SYSPRO."],
            ["Accounting", "Tally and QuickBooks, for invoices, payments and balances."],
            ["Email and collaboration", "Office 365, Outlook, Google Workspace, Gmail, Zoom and Teams."],
            ["Marketing automation", "Email marketing and campaign platforms, including Sugar Market."],
            ["Documents and e-signature", "SharePoint, Dropbox and DocuSign."],
            ["Data intelligence", "ZoomInfo and LinkedIn Sales Navigator for prospecting."],
            ["Support and portals", "Ticketing tools and self-service customer portals."],
            ["E-commerce and payments", "Online stores and payment platforms."],
            ["Inventory and logistics", "Stock, warehouse and delivery systems."],
            ["BI and reporting", "Dashboards and business intelligence tools."],
            ["Custom apps and databases", "Internal systems and third-party cloud platforms."]], [3200, 6580])),
     sec("ERP integration",
        F(("Eyebrow", "CRM and ERP"), ("H2", "SugarAI integration with ERP systems"),
          ("Intro", "With Sugar for SYSPRO and other ERP connectors, sellers see what's happening in each account, what's at risk and where to focus next.")),
        ("table", ["Use case", "What it gives you"], [
            ["Customer master data", "One account record in CRM and ERP."],
            ["Sales orders", "Orders created and updated from SugarAI."],
            ["Products and pricing", "Current prices while quoting."],
            ["Inventory", "Stock levels visible inside the CRM."],
            ["Invoices and payments", "Payment status on every account."],
            ["Quote to order", "Approved quotes become ERP orders automatically."],
            ["Accounts and contracts", "Contract terms in step across systems."],
            ["Pipeline and transactions", "Opportunities linked to real ERP sales."]], [3200, 6580])),
     sec("Key use cases",
        F(("Eyebrow", "Use cases"), ("H2", "Key CRM integration use cases")),
        ("sub", "Seven points (heading / copy):"),
        ("items", [
            ("Lead-to-order automation", "Leads become opportunities, quotes, orders and invoices across CRM, ERP and accounting."),
            ("Unified customer view", "Profiles, emails, sales activity, invoices, payments and tickets in one view."),
            ("Sales and finance alignment", "Credit status, outstanding invoices and payment history, before every quote."),
            ("Real-time data sync", "Real-time or scheduled sync, matched to how fresh each record must be."),
            ("Automated reporting", "Sales, customer, financial and pipeline reports from integrated data."),
            ("Less manual work", "Fewer spreadsheets, email follow-ups and duplicate records."),
            ("Data for SugarAI's AI", "Order history gives Sugar Predict and Smart Prompts real buying signals to act on.")])),
     sec("Our integration process",
        F(("Eyebrow", "How HLB HAMT works"), ("H2", "Our CRM integration approach"),
          ("Intro", "Strategy, design, development, testing, deployment and ongoing support, planned as part of your CRM implementation.")),
        ("sub", "Five-step process (step / what happens / your team's role / deliverable):"),
        ("table", ["Step", "What happens", "Your team's role", "Deliverable"], [
            ["01 Plan", "We map your systems, data and which one owns each record.", "Share system details and owners.", "Integration map"],
            ["02 Design", "Fields, sync direction, frequency, security and error handling agreed.", "Agree which system owns each record.", "Integration specification"],
            ["03 Build", "Connector, add-on or API integration configured in a test environment.", "Provide test access to each system.", "Working integration"],
            ["04 Test", "End-to-end tests with real volumes and edge cases.", "Check results with real data.", "Test sign-off"],
            ["05 Go live and support", "Deployment, monitoring and ongoing support so data keeps flowing.", "Report anything unexpected.", "Live integration and run guide"]], [1900, 4000, 2100, 1780])),
     sec("Benefits",
        F(("Eyebrow", "Benefits"), ("H2", "Benefits of CRM integration"), ("Intro", "What changes when SugarAI is connected to the systems you already run.")),
        ("sub", "Seven cards (heading / copy):"),
        ("items", [
            ("No manual data entry", "Data entered once flows to every system that needs it."),
            ("Better data accuracy", "One consistent customer record across sales, finance and operations."),
            ("Faster sales and finance workflows", "Lead-to-order and order-to-cash steps run without delays."),
            ("Unified customer view", "Orders, invoices, emails and meetings on one account."),
            ("Better customer experience", "Prices, stock and order status ready when customers ask."),
            ("Stronger management visibility", "Reports and forecasts built on CRM and ERP numbers that match."),
            ("A scalable foundation", "Secure, flexible connections that grow with new systems and teams.")])),
     sec("CTA",
        F(("Eyebrow", "Get started"), ("H2", "Bring your ERP data into SugarAI"),
          ("Body", "Tell us your ERP and systems, and we'll recommend the right integration."), ("Button", "Plan your integration"))),
     sec("Why HLB HAMT",
        F(("Eyebrow", "Why choose us"), ("H2", "Why choose our CRM integration services")),
        ("table", ["Reason", "What it means"], [
            ["SugarAI integration expertise", "An Elite SugarAI partner, and an SAP and Sage partner."],
            ["Multi-system experience", "CRM, ERP, accounting and e-invoicing in one team."],
            ["Custom API solutions", "Connections built for your systems and data."],
            ["Secure, scalable architecture", "Authentication, access control and encrypted transfers."],
            ["Business-focused delivery", "Scoped around your processes, not just fields."],
            ["Minimal disruption", "Built and tested before go-live, so teams keep working."]], [3600, 6180])),
     sec("Technology capabilities",
        F(("Eyebrow", "Capabilities"), ("H2", "Technology and integration capabilities")),
        ("table", ["Tag", "Heading", "Copy"], [
            ["Connect", "REST APIs, webhooks and middleware", "Cloud-to-cloud and on-premise-to-cloud integration."],
            ["Data", "Migration, transformation and master data sync", "Real-time or scheduled, with error logs and exception handling."],
            ["Control", "Role-based access and custom workflows", "Plus dashboard and reporting integration."]], [1600, 3800, 4380])),
     sec("Proven"),
     sec("Related services",
        F(("Eyebrow", "Related services"), ("H2", "Explore more SugarAI services")),
        ("sub", "Service link cards:"),
        ("table", ["Card", "Copy", "Link to"], [
            ["Implementation Services", "Configure SugarAI around how your teams sell.", "/sugarai/implementation"],
            ["CRM Migration", "Move from your existing CRM or Excel with history intact.", "/sugarai/migration"],
            ["Customization & Development", "Modules, fields and workflows built cleanly.", "/sugarai/customization"],
            ["Support & Managed Services", "Ongoing help and optimization after go-live.", "/sugarai/support"]], [2600, 4680, 2500])),
     sec("CTA",
        F(("Eyebrow", "Get started"), ("H2", "Connect SugarAI to the systems you already run."),
          ("Body", "Talk to our integration team in Dubai."), ("Button", "Talk to an integration specialist"))),
     sec("FAQ",
        F(("Eyebrow", "Common questions"), ("H2", "CRM integration questions we are asked most.")),
        ("faq", [
            ("What is CRM integration?", "Linking your CRM with ERP, accounting, email, marketing, reporting or custom platforms, so data flows between them and every department sees the same picture."),
            ("What types of CRM integration are there?", "Ready-built connectors, Marketplace add-ons, REST APIs, webhooks or middleware, and scheduled data loads, each one-way or two-way."),
            ("Can SugarAI integrate with SAP, Oracle, NetSuite and Dynamics 365?", "Yes, through ready-built connectors, APIs or middleware, depending on your systems and needs."),
            ("Can SugarAI connect to Tally and QuickBooks?", "Yes. Customer data, invoices, payment status and outstanding balances stay in sync."),
            ("Can email platforms be connected?", "Yes. Office 365, Outlook, Google Workspace and Gmail, capturing emails, meetings, contacts and follow-ups."),
            ("Do you provide custom REST API integration?", "Yes. We connect SugarAI to third-party apps, internal systems, portals and databases."),
            ("Is CRM integration secure?", "Yes. Integrations use secure authentication, access control, encrypted communication, audit logs and controlled data exchange."),
            ("How long does CRM integration take?", "Simple connections are quick. Multi-system work follows a clear plan, and Sugar Predict can be ready in under a week from an ERP data export."),
            ("Can you help with e-invoicing?", "HAMT is an MOF-accredited e-invoicing service provider in the UAE, so CRM, ERP and e-invoicing sit with one team."),
            ("Will integrations keep working after upgrades?", "We build on supported connectors and APIs, and test integrations when new SugarAI releases arrive.")])),
    ]


def patch(pages):
    for p in pages:
        if p["slug"] == "integration":
            p["meta"]["description"] = "CRM integration services for SugarAI. HLB HAMT connects SugarAI to ERP, accounting, email, marketing and custom systems across the UAE."
            p["meta"]["secondary"] += ", SugarAI REST API integration, SugarAI ERP connectors"
            secs = sections()
            for i, s in enumerate(secs, 1):
                s["h"] = f"{i}. {s['h']}"
            p["sections"] = secs
    return pages
