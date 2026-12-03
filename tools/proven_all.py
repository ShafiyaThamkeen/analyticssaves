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
 "migration": ("Results after moving to SugarAI", "What changed for businesses that left spreadsheets and old CRMs behind.", [
    ["1,100%", "Increase in pipeline", "A large tea and beverage producer, after moving from spreadsheets to SugarAI."],
    ["67%", "Increase in efficiency", "An advanced materials company, after replacing a homegrown CRM that only about half its sales team used."],
    ["40%", "Less manual work", "A specialty glass manufacturer, after replacing a CRM built in the early 2000s."],
    ["70%", "Less manual paperwork", "A financial services firm, after HLB HAMT migrated legacy data and spreadsheets into SugarCRM."],
 ]),
 "consulting": ("Results from getting CRM right", "What a clear process and the right design delivered for SugarAI customers.", [
    ["12%", "Growth in 12 months", "A medical products supplier, after using Sugar Predict to prioritise which accounts to visit."],
    ["45%", "Lead-to-opportunity conversion", "A manufacturer, after building one consistent sales process in Sugar."],
    ["20%+", "Yearly growth on target product lines", "A truck dealer, after focusing sellers with Sugar Predict."],
    ["96%", "Customer satisfaction", "SugarAI's satisfaction rating across its customers."],
 ]),
 "support": ("Results from well-run SugarAI systems", "What SugarAI customers achieved with streamlined service and support processes.", [
    ["40%", "More cases handled", "An office supplies wholesaler, after streamlining its processes in Sugar."],
    ["25%", "Faster technical support responses", "An electrical technology manufacturer, after centralising requests across more than 70 countries."],
    ["93%", "Customer satisfaction", "A security services company, after integrating Sugar with its ERP for one customer view."],
    ["74%", "More efficient reporting", "A safety equipment distributor, after moving its sales reporting into Sugar."],
 ]),
 "training": ("Results from strong adoption", "Adoption SugarAI customers reached with the right training and rollout.", [
    ["30% → 95%", "CRM adoption", "An electrical materials manufacturer, after a focused push on adoption with Sugar."],
    ["100%", "User adoption across 65 reps", "A washroom products manufacturer, which trained power users as peer coaches for independent reps."],
    ["100%", "CRM user adoption", "A car leasing company, after rolling SugarAI out to its whole team."],
    ["90%", "CRM adoption", "A title insurance company, after automating sales and marketing in Sugar."],
 ]),
 "customization": ("Results from tailored SugarAI systems", "What customized modules and workflows delivered.", [
    ["70%", "Shorter call wait times", "A remote tech support provider, after HLB HAMT built custom partner and customer modules."],
    ["60%", "Year-over-year growth", "A loan brokerage running all operations on 200+ automated workflows in Sugar."],
    ["2x", "Order throughput", "A telecoms provider, with the same team, after automating its order processes in Sugar."],
    ["20 hours", "Saved every week", "A stem cell storage company, which runs laboratory and compliance processes in a customized Sugar system."],
 ]),
 "integration": ("Results from connected CRM and ERP", "What SugarAI customers achieved once ERP data reached their sellers.", [
    ["$100K", "Recovered from one account", "A building supplies distributor, after ERP integration flagged a dormant customer."],
    ["21%", "Company growth", "A foodservice wholesaler, using Sugar Predict on its ERP data."],
    ["218%", "Increase in business", "An automotive dealership and parts group, after rolling out Sugar Predict to its sales team."],
    ["23%", "More invoices year on year", "A coffee supplier, after acting on ERP buying data in Sugar Predict."],
 ]),
 "health-check": ("Results from fixing what holds a CRM back", "What SugarAI customers gained by acting on gaps they hadn't seen.", [
    ["58%", "Sales uplift", "An office products supplier, which credits Sugar Predict, among other factors, for finding overlooked opportunities."],
    ["£150K", "From a single campaign", "A truck dealership, after Sugar Predict showed which customers were missing consumables."],
    ["22%", "Database growth", "An online used car retailer, after automating how customer data is captured."],
    ["10%", "More productivity and time saved", "A full-service truck dealership, after giving reps clearer priorities."],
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
