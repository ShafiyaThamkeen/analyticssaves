"""Real, sourced stat rows and Proven rows for the new pages (rows 9-38).
Stat row: (figure, label, description). Proven: (h2, intro, [(figure, label, context)]) or None to drop.
Every figure is from sugarai.com, SugarAI case studies and blog, the input PDFs, Nucleus Research,
or hamtinfotech.com. Customer names are kept off the page. Sources: see SOURCES at the end."""

HLB = [("25+ years", "HLB HAMT expertise", "Advising and delivering technology for businesses since 1999."),
       ("3,000+", "Clients served", "HLB HAMT clients across audit, tax, advisory and technology."),
       ("450+", "HLB HAMT professionals", "Business and technology experts behind every project.")]

S = {}
S["sugar-sell"] = ([
  ("58%", "Annual sales uplift", "An office supplies dealer, after a year selling with Sugar Sell and Sugar Predict."),
  ("4x", "Pipeline growth", "An industrial supplier, after moving its sellers onto Sugar Sell."),
  ("+21%", "Revenue growth", "Reported by SugarAI customers selling with the platform.")],
 ("Sugar Sell results", "What B2B sales teams achieved with Sugar Sell.", [
  ("44%", "Above annual sales goal", "An automotive components manufacturer, after moving from spreadsheets to Sugar Sell."),
  ("42%", "Pipeline growth", "The same manufacturer, with every deal tracked in one place."),
  ("13%", "Higher hit rate", "Better-qualified deals and clearer next steps."),
  ("14%", "More value per vehicle", "Sellers saw the full account and sold more per order.")]))
S["sugar-serve"] = ([
  ("40%", "More cases handled", "A workplace solutions provider, after automating case work in SugarAI."),
  ("25%", "Faster support responses", "An electrical manufacturer's technical support team on SugarAI."),
  ("93%", "Customer satisfaction", "A security services provider running service on SugarAI.")],
 ("Service results", "What service teams achieved with SugarAI.", [
  ("70%", "Shorter call wait times", "A remote technical support operation, after HLB HAMT set up SugarCRM case handling."),
  ("96%", "Customer satisfaction", "SugarAI's satisfaction rating across its customers."),
  ("24/7", "Support availability", "Always-on support for SugarAI customers."),
  ("1M+", "SugarAI users", "A platform proven at scale worldwide.")]))
S["sugar-market"] = ([
  ("95%", "Quicker campaign creation", "Reported by SugarAI customers using Sugar Market."),
  ("50%", "Less team workload", "Marketing teams automating campaigns in Sugar Market."),
  ("25%", "Higher click-through rates", "Sugar Market customers using targeted, personalised campaigns.")],
 ("Marketing results", "What marketing and sales automation delivered for SugarAI customers.", [
  ("17%", "More sales from web enquiries", "A healthcare services company, after automating marketing and sales in SugarAI."),
  ("7%", "More sales by phone", "The same company, with leads followed up faster."),
  ("20 hours", "Saved every week", "Time returned to the team through automation."),
  ("22%", "Database growth", "A services business growing its marketing database with SugarAI.")]))
S["sugar-predict"] = ([
  ("21%", "Sales increase from alerts", "A food and beverage wholesaler acting on Sugar Predict alerts."),
  ("8%", "Sales increase in two months", "A supplies distributor in its first two months on Sugar Predict."),
  ("< 1 week", "To system-ready", "On average, from receiving your ERP data.")],
 ("Sugar Predict results", "What distributors and wholesalers achieved with Sugar Predict.", [
  ("40%", "Revenue growth from existing customers", "A food and beverage wholesaler, after spotting changing buying habits early."),
  ("20%", "Less time on reporting", "The same wholesaler, with automated reports replacing manual analysis."),
  ("23%", "More invoices year on year", "A coffee distributor using Sugar Predict insights."),
  ("12%", "Growth in 12 months", "A veterinary products supplier focusing visits with Sugar Predict.")]))
S["automate"] = ([
  ("40%", "Less manual work", "A glass manufacturer, after automating its processes in SugarAI."),
  ("30%", "Productivity boost", "The same manufacturer, with routine steps handled by workflows."),
  ("40%", "Faster lead processing", "An electrical manufacturer processing trade fair leads in SugarAI.")],
 ("Automation results", "What workflow automation delivered for SugarAI customers.", [
  ("67%", "Efficiency increase", "An advanced materials manufacturer, after standardising its process in SugarAI."),
  ("50%", "Less admin time", "A building products manufacturer on key processes."),
  ("2x", "Order throughput", "A telecoms provider, after automating order handling."),
  ("100%", "Leads and opportunities tracked", "Every lead followed through the same process.")]))
S["ai-features"] = ([
  ("+21%", "Revenue growth", "Reported by SugarAI customers using AI-guided selling."),
  ("+67%", "Efficiency increase", "Reported by SugarAI customers after adopting the platform."),
  ("8%", "More recurring revenue per account", "Average for SugarAI customers using ERP-connected insight.")],
 ("SugarAI AI in numbers", "Results and recognition for SugarAI's AI-driven CRM.", [
  ("7%", "Higher win rates", "Average improvement for SugarAI customers using ERP-connected insight."),
  ("1,100%", "Pipeline increase", "A manufacturer, after guided selling in SugarAI."),
  ("96%", "Customer satisfaction", "SugarAI's satisfaction rating across its customers."),
  ("1M+", "SugarAI users", "Using SugarAI worldwide.")]))
S["smart-prompts"] = ([
  ("7%", "Higher win rates", "Average improvement for SugarAI customers acting on account insight."),
  ("13%", "Higher hit rate", "An automotive components manufacturer with guided next steps."),
  ("10%", "More productive reps", "A truck dealer's sales team, better organised with SugarAI prompts.")],
 None)
S["sugar-cube"] = ([
  ("20%", "Less time on analysis", "A food and beverage wholesaler, after replacing manual reports."),
  ("50%", "Less admin time", "A building products manufacturer on key processes."),
  ("+67%", "Efficiency increase", "Reported by SugarAI customers after adopting the platform.")],
 None)
S["meeting-prep"] = ([
  ("5 min", "Meeting prep", "Down from 45 minutes of spreadsheet prep, with SKU trends and margin health ready."),
  ("300%", "More customer visits", "A commercial vehicle dealer, with sellers better prepared for each call."),
  ("$8,500", "From one sales call", "An auto parts distributor, after preparing with account insight.")],
 None)
S["connect-plus"] = ([
  ("20 hours", "Saved every week", "A healthcare services company, after automating follow-ups in SugarAI."),
  ("30%", "Productivity boost", "A glass manufacturer, with less manual admin."),
  ("+40%", "Efficiency increase", "Reported by SugarAI customers handling more work with the same team.")],
 None)
S["cross-sell"] = ([
  ("5%", "More aftermarket sales", "A truck dealer acting on cross-sell alerts."),
  ("6%", "Parts revenue growth", "The same dealer, without hiring additional reps."),
  ("$100k", "From one reactivated account", "A building products distributor, after an alert flagged a lapsed customer.")],
 ("Cross-sell results", "What account growth alerts delivered for SugarAI customers.", [
  ("20%", "Growth on target lines", "A truck dealer focusing sellers on cross-sell opportunities."),
  ("218%", "Increase in business", "A commercial vehicle dealer, using Sugar Predict for product launches."),
  ("£150,000", "From one campaign", "A truck dealership targeting customers with gaps in what they buy."),
  ("8,800", "Opportunities identified", "A B2B company reviewing every client account.")]))
S["churn"] = ([
  ("£300,000", "Revenue retained", "A UK distributor, after acting on declining-account alerts."),
  ("80–90%", "Customer retention", "A food and beverage wholesaler using Sugar Predict."),
  ("100%", "Client coverage", "A B2B company, with no account left unreviewed.")],
 ("Retention results", "What early-warning insight delivered for SugarAI customers.", [
  ("24%", "Increase in sales", "A truck dealership acting on slipping-account alerts."),
  ("21%", "Overall growth", "A food and beverage wholesaler, after spotting shifts in buying habits early."),
  ("8%", "More recurring revenue per account", "Average for SugarAI customers using ERP-connected insight."),
  ("700", "Active clients covered", "A B2B company managing every account in SugarAI.")]))
S["lead-scoring"] = ([
  ("45%", "Lead-to-opportunity conversion", "A manufacturer managing every lead in SugarAI."),
  ("200", "New leads a month", "Handled by the same manufacturer's sales team."),
  ("5%", "Lift in customer acquisition", "A seller crediting SugarAI insight for new-customer growth.")],
 None)
S["ai-campaigns"] = ([
  ("25%", "Higher click-through rates", "Sugar Market customers running targeted, personalised campaigns."),
  ("95%", "Quicker campaign creation", "Reported by SugarAI customers using Sugar Market."),
  ("£150,000", "From one campaign", "A truck dealership targeting the right customers with the right offer.")],
 None)
for k, d in [("from-salesforce", "Salesforce"), ("from-zoho", "Zoho CRM"), ("from-hubspot", "HubSpot")]:
    S[k] = ([
      ("100%", "User adoption", "A commercial washroom products manufacturer, after moving to SugarAI."),
      ("139%", "Return on investment", "A healthcare technology company, after replacing its old CRM with SugarAI."),
      ("4,000+", "Companies on SugarAI", "Businesses in 120+ countries selling with SugarAI.")], None)
S["from-salesforce"] = (S["from-salesforce"][0], ("After the move", "What businesses achieved after switching to SugarAI.", [
  ("$1M", "Average annual benefit", "A healthcare technology company, after replacing its CRM."),
  ("100%", "Adoption within 90 days", "A truck dealer, after moving its team onto SugarAI."),
  ("90%", "CRM adoption", "A financial services firm on SugarAI."),
  ("3,000+", "HLB HAMT clients", "Served across audit, tax, advisory and technology.")]))
S["from-excel"] = ([
  ("44%", "Above annual sales goal", "An automotive components manufacturer, after moving from Excel to SugarAI."),
  ("9 → 1", "Systems unified", "A community services organisation, after consolidating into SugarAI."),
  ("16", "Locations in one CRM", "A security systems company, unified on SugarAI.")],
 ("Results after leaving spreadsheets", "What one shared CRM delivered for SugarAI customers.", [
  ("42%", "Pipeline growth", "The same manufacturer, with every deal visible."),
  ("20+", "Dealerships connected", "A vehicle manufacturer, with dealer data in one place."),
  ("100%", "User adoption", "A car leasing company, after moving onto SugarAI."),
  ("4 months", "To value", "A vehicle sales business, from go-live to results.")]))
S["erp-integration"] = ([
  ("180+", "ERP integrations", "SugarAI connects to the ERP you already run."),
  ("8%", "More recurring revenue per account", "Average for SugarAI customers combining CRM and ERP data."),
  ("7%", "Higher win rates", "Average for SugarAI customers combining CRM and ERP data.")],
 ("CRM plus ERP results", "What connected CRM and ERP data delivered for SugarAI customers.", [
  ("21%", "Sales increase from alerts", "A food and beverage wholesaler acting on ERP-based alerts."),
  ("2x", "Order throughput", "A telecoms provider, with orders flowing between systems."),
  ("+$3.8m", "In 2 months", "An office products wholesaler using ERP-connected insight."),
  ("25%", "More productive reps", "An MRO distributor, after HLB HAMT built a central customer database.")]))
S["m365-google"] = ([
  ("20 hours", "Saved every week", "A healthcare services company, with emails and follow-ups automated."),
  ("+40%", "Efficiency increase", "Reported by SugarAI customers with activity captured automatically."),
  ("1M+", "SugarAI users", "Working in SugarAI alongside their everyday tools.")],
 None)
S["b2b-crm"] = ([
  ("+21%", "Revenue growth", "Reported by B2B customers selling with SugarAI."),
  ("+44%", "Annual sales", "An automotive components manufacturer on SugarAI."),
  ("4,000+", "Companies", "In 120+ countries selling with SugarAI.")],
 ("B2B results", "What manufacturers and distributors achieved with SugarAI.", [
  ("11x", "Customer base growth", "Reported by a SugarAI customer."),
  ("+$1M", "Annual benefit", "Reported by a SugarAI customer."),
  ("60%", "Year-over-year growth", "A financial services provider growing with SugarAI."),
  ("95%", "Forecast accuracy", "A building products manufacturer on SugarAI.")]))
S["custom-crm"] = ([
  ("50%", "Faster customization", "Approximate reduction in customization timelines for SugarAI customers."),
  ("25+ years", "HLB HAMT expertise", "Advising and delivering technology since 1999."),
  ("100+", "Technology specialists", "HLB HAMT specialists across CRM, ERP, data and integration.")],
 None)
S["secure-crm"] = ([
  ("3", "SSO protocols", "LDAP, SAML and OIDC."),
  ("120 days", "Data access after leaving", "Your data stays retrievable if you ever move on."),
  ("2", "Deployment options", "SugarCloud on AWS with regional data residency, or on premise.")],
 None)
S["account-mgmt"] = ([
  ("100%", "Client coverage", "A B2B company, with every account reviewed in SugarAI."),
  ("8,800", "Opportunities identified", "The same firm, across 700 active clients."),
  ("8%", "More recurring revenue per account", "Average for SugarAI customers using account insight.")],
 ("Account growth results", "What account managers achieved with SugarAI.", [
  ("58%", "Sales uplift", "An office supplies dealer growing existing accounts."),
  ("14%", "Growth year on year", "A commercial vehicle dealer on SugarAI."),
  ("20%", "Growth on target lines", "A truck dealer focusing on key accounts."),
  ("12%", "Growth in 12 months", "A veterinary products supplier prioritising account visits.")]))
S["forecasting"] = ([
  ("95%", "Forecast accuracy", "A building products manufacturer, in its best months on SugarAI."),
  ("1,100%", "Pipeline increase", "A manufacturer, with every opportunity tracked in SugarAI."),
  ("7%", "Higher win rates", "Average improvement for SugarAI customers.")],
 ("Pipeline results", "What pipeline visibility delivered for SugarAI customers.", [
  ("400", "Opportunities opened and closed", "The same manufacturer, managed in one pipeline."),
  ("42%", "Pipeline growth", "An automotive components manufacturer."),
  ("4x", "Pipeline growth", "An industrial supplier on Sugar Sell."),
  ("13%", "Higher hit rate", "Better-qualified deals in the forecast.")]))
S["cpq"] = ([
  ("14 days", "Quote turnaround", "A geosynthetics manufacturer, after streamlining quoting in SugarAI."),
  ("2x", "Order throughput", "A telecoms provider, after automating order handling."),
  ("14%", "More value per order", "An automotive components manufacturer selling more per vehicle.")],
 None)
S["buyers-guide"] = ([
  ("139%", "Return on investment", "A healthcare technology company that chose SugarAI to replace its CRM."),
  ("96%", "Customer satisfaction", "SugarAI's satisfaction rating across its customers."),
  ("4,000+", "Companies", "In 120+ countries chose SugarAI.")],
 None)
S["tech-saas"] = ([
  ("$1M", "Net new revenue", "A business software company, after selling with SugarAI."),
  ("60%", "Year-over-year growth", "A financial services provider growing with SugarAI."),
  ("90%", "CRM adoption", "A financial services firm on SugarAI.")],
 None)
S["ticketing"] = ([
  ("40%", "More cases handled", "A workplace solutions provider, after automating case work in SugarAI."),
  ("25%", "Faster support responses", "An electrical manufacturer's technical support team."),
  ("70%", "Shorter call wait times", "A remote technical support operation, after HLB HAMT set up SugarCRM.")],
 ("Support results", "What service teams achieved on SugarAI.", [
  ("93%", "Customer satisfaction", "A security services provider running service on SugarAI."),
  ("96%", "Customer satisfaction", "SugarAI's rating across its customers."),
  ("24/7", "Support availability", "Always-on support for SugarAI customers."),
  ("+40%", "Efficiency increase", "Reported by SugarAI customers.")]))

SOURCES = {
 "sugarai.com homepage": "+21% revenue, +67% efficiency, 11x customer base, +$1M annual benefit, +1,100% pipeline, +44% sales, +$3.8m in 2 months, +40% efficiency, 4,000+, 1M+, 120+, 180+, 96%",
 "sugarai.com/product/sugar-sell": "58% (Office360), 4x (LGG Industrial), 5% aftermarket (Sun State)",
 "sugarai.com/product/sugar-market": "95%, 50%, 25%",
 "sugarai.com/product/sugar-predict": "21% alerts, 8% two months, 5% acquisition, 180+ ERPs",
 "sugarai.com/product/sugar-serve": "24/7",
 "Case studies": "Agfa 139% / $1M; American Specialties 100%; Access Group $1M; Cells4Life 17%/7%/20h; Country Fare 21%/~20%/80-90%; Creative Foam 44/42/13/14%; credaris 60%; Deutsche Telefon 2x; FSIoffice 40%; Geosynthetics 14 days; Jayco 20+; Kreato 100%/8,800/700; Materion 67%/100%; Motus 14%/218%/300%; Protection One 93%; Speedpanel 95%/50%; Sun State 6%/5%/10%/100% in 90 days; Tangelo 22%; Tetley 1,100%/400; UNIRROL 200/45%; Vetri Speciali 40%/30%; WFG 90%; Wieland 40%/25%; Barnardos 9 systems; Securiton 16 locations; Military Autosource 4 months; Select Car Leasing 100%",
 "sugarai.com/blog": "Helapet 12%; Nextran 20%; Kimbo 23%; New Castle $100k; Sybron £300,000; Auto Wares $8,500; Chassis Cab 24%/£150,000; 45->5 min prep",
 "Sugar Predict Focus Gap guide (PDF)": "40% existing-customer revenue, 21% growth, 20% efficiency, <1 week system-ready",
 "Nucleus Research (Apr 2025)": "8% recurring revenue per account, 7% win rates, ~50% faster customization",
 "sugarai.com security & pricing": "3 SSO protocols, MFA on all systems, 120-day data access",
 "hamtinfotech.com": "25+ years, 3,000+ clients, 450+ professionals, 100+ specialists, 25% rep productivity (MRO distributor), 70% shorter call wait times (remote tech support)",
}
