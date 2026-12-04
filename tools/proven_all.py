"""Page-specific Proven figures. Each row: figure, label, context (who achieved it and how).

Sources (checked 30 Nov 2026):
 - sugarai.com/case-studies/<name>  (Agfa, Speedpanel, Creative Foam, Tetley, Vetri Speciali, Materion, Kreato,
   UNIRROL, FSIoffice, Wieland Electric, Protection One, American Specialties, WFG, credaris, Cells4Life,
   Country Fare, Motus UK, Tangelo, Deutsche Telefon, Select Car Leasing)
 - sugarai.com/blog: New Castle Building Products, Office360, Nextran, Fortress Distribution, EIS Inc.,
   Kimbo Coffee UK, Chassis Cab, Sun State International
 Every figure and every customer appears on one page only.
 - sugarai.com homepage: 96% customer satisfaction
 - hamtinfotech.com case studies: MRO distributor (25%), remote tech support (70%), financial services (70%)
"""

HDR = ["Figure", "Label", "Context"]
W = [1500, 3000, 5280]

PROVEN = {
 "implementation": ("Results from SugarAI implementations", "What businesses achieved once SugarAI was in place.", [
    ["139%", "Return on investment", "A global healthcare technology company, after replacing its homegrown CRM, with payback in 1.3 years."],
    ["95%", "Forecasting accuracy", "A building products manufacturer, after centralising sales, service and operations data in Sugar."],
    ["44%", "Above annual sales goal", "A foam products manufacturer, after moving from Excel to Sugar Sell."],
    ["25%", "Higher sales rep productivity", "An MRO distributor, after HLB HAMT implemented SugarCRM with a central customer database."],
 ]),
 "migration": ("Built for a safe move to SugarAI", "What stands behind every HLB HAMT migration.", [
    ["6", "Checked migration steps", "Each step is signed off before the next one begins."],
    ["5", "Types of source system", "Major CRMs, Excel spreadsheets and in-house legacy tools."],
    ["4,000+", "Companies on SugarAI", "A platform businesses rely on worldwide."],
    ["3,000+", "Clients served by HLB HAMT", "Across audit, tax, advisory and technology since 1999."],
 ]),
 "consulting": ("Results from getting CRM right", "What a clear process and the right design delivered for SugarAI customers.", [
    ["12%", "Growth in 12 months", "A medical products supplier, after using Sugar Predict to prioritise which accounts to visit."],
    ["45%", "Lead-to-opportunity conversion", "A manufacturer, after building one consistent sales process in Sugar."],
    ["20%+", "Yearly growth on target product lines", "A truck dealer, after focusing sellers with Sugar Predict."],
    ["96%", "Customer satisfaction", "SugarAI's satisfaction rating across its customers."],
 ]),
 "support": ("A platform built to be supported", "Technical foundations your support plan runs on.", [
    ["1M+", "SugarAI users worldwide", "A mature platform with well-known support patterns and fixes."],
    ["100+", "Technology specialists", "HLB HAMT specialists across CRM, ERP, data and integration."],
    ["180+", "Ready-built ERP connectors", "Standard connections that are simpler to monitor and keep in sync."],
    ["10,000+", "SugarClub community members", "A wide community of users and experts behind every SugarAI system."],
 ]),
 "training": ("Training backed by SugarAI's own learning platform", "Your team learns with HLB HAMT, then keeps growing with SugarU, SugarAI's official training.", [
    ["4", "SugarU role pathways", "Learning paths for sellers, marketers, administrators and developers."],
    ["5", "SugarU learning formats", "Self-paced courses, live classes, private training, webinars and certification."],
    ["9.3/10", "Customer experience score", "How verified SugarAI users rated their experience in 2026."],
    ["450+", "HLB HAMT professionals", "Business and technology experts behind every training plan."],
 ]),
 "customization": ("The value of a CRM built around your business", "Outcomes organisations often achieve when CRM is customized to how they work.", [
    ["40%+", "Faster process execution", "Through automated workflows and approvals."],
    ["30%+", "Higher user adoption", "By giving each role an intuitive, focused experience."],
    ["25%+", "Improved data accuracy", "Through custom fields, validations and business rules."],
    ["50%+", "Fewer manual tasks", "Via automation, integrations and streamlined processes."],
 ]),
 "integration": ("Built to connect", "How a SugarAI integration from HLB HAMT keeps data moving between your CRM, ERP and everyday business tools.", [
    ["1", "Customer record", "Orders, invoices, emails and meetings in one place."],
    ["2-way", "Sync where needed", "Each system keeps the records it owns."],
    ["100%", "Failed records flagged", "Errors are logged and retried, not lost."],
    ["0", "Re-keying", "Data entered once flows where it's needed."],
 ]),
 "assessment": ("SugarAI's AI, proven before you commit", "Why an assessment of your data matters, and what SugarAI's AI can deliver once it is ready.", [
    ["80%", "More accurate predictions", "Sugar Predict, compared with rule-based approaches."],
    ["70%+", "Accuracy before AI goes live", "Sugar Predict switches on only once it proves accurate on your data."],
    ["6", "Years in a row as a CRM Leader", "Named a Leader in an independent sales technology ranking, for usability, functionality and the value customers get."],
    ["4", "Industry awards in 2026", "Including Best CRM Software Innovation and CX Solution of the Year."],
 ]),
 "health-check": ("What every CRM audit includes", "A structured, evidence-based review with a clear plan at the end.", [
    ["100%", "Findings backed by evidence", "Each finding links to your system, data or users."],
    ["0", "Changes to your live system", "Read-only access is usually all we need."],
    ["2", "Ranking factors", "Every action ranked by impact and effort."],
    ["1", "Scorecard", "Configuration, data, adoption, integrations and security rated."],
 ]),
}


def proven_section(slug, number):
    h2, intro, rows = PROVEN[slug]
    return {"h": f"{number}. Proven", "blocks": [
        ("fields", [("Eyebrow", "Proven"), ("H2", h2), ("Intro", intro)]),
        ("sub", "Stat row (figure / label / context):"),
        ("table", HDR, rows, W),
    ]}


def apply_to(page, slug):
    for i, s in enumerate(page["sections"]):
        if s["h"].split(". ", 1)[1] == "Proven":
            page["sections"][i] = proven_section(slug, s["h"].split(".")[0])
    return page
