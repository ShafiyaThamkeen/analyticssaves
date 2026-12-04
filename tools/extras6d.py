"""Final pass: fuller benefit cards so each page reaches 1,300-1,400 words."""
import extras6c

BEN_ADD = {
 "support": {
   "Predictable support": " You always know who to call and what happens next.",
   "A CRM that keeps improving": " Small changes add up month after month.",
   "Higher adoption": " Users get answers quickly, so they keep using SugarAI.",
   "Cleaner data": " Reports stay accurate and the AI stays useful.",
   "Clear reporting": " Leaders see progress at every review.",
   "Less risk": " Everything is documented and shared.",
 },
 "training": {
   "Faster adoption": " Teams see value early.",
   "Better data": " Complete records make reports and AI more reliable.",
   "More value from AI": " Recommendations turn into calls, quotes and orders.",
   "Confident managers": " Pipeline reviews focus on actions, not data checks.",
   "Self-sufficient admins": " Fewer support requests for everyday tasks.",
   "Faster ramp-up": " AI account summaries help them get up to speed.",
 },
 "customization": {
   "A CRM that fits": " Users don't need workarounds or side spreadsheets.",
   "Less manual work": " Teams spend more time with customers.",
   "Easy upgrades": " Including new AI capabilities.",
   "Lower running costs": " Fewer specialist hours are needed later.",
   "Better data": " The information your business relies on is captured consistently.",
   "In-house control": " Bigger changes still come to us.",
 },
 "integration": {
   "One customer picture": " Sellers stop switching between systems.",
   "No double entry": " Teams save time and avoid mismatched records.",
   "Faster quotes": " Customers get answers sooner.",
   "Smarter AI": " Recommendations reflect what customers actually buy.",
 },
 "health-check": {
   "A clear starting point": " Based on evidence, not opinions.",
   "Priorities, not a wish list": " Quick wins are separated from bigger projects.",
   "Better data": " Clean data makes reports and AI more reliable.",
   "Higher adoption": " With practical steps to remove them.",
   "Lower risk": " Before they become a problem.",
   "AI readiness": " And what to fix first.",
 },
 "consulting": {
   "A faster implementation": " Fewer surprises and change requests during the build.",
 },
}


NUM_ADD = {
 "support": {"Integration monitoring": " Failed syncs are flagged and fixed quickly."},
 "customization": {"Custom modules": " Each one linked to the right accounts and contacts.",
                   "Workflows and approvals": " Including escalations and reminders.",
                   "Quotes and product catalogues": " With approval rules for discounts and pricing.",
                   "Industry data": " Added as linked modules, not side spreadsheets."},
 "integration": {"ERP": " With one-way or two-way sync.", "Reporting": " For leaders who want one view of sales and finance."},
 "health-check": {"Processes and automation": " Including approvals nobody follows any more.",
                  "Integrations": " And whether sync errors are being caught.",
                  "Security and access": " Including leavers who still have access.",
                  "Configuration": " Unused fields and modules are flagged.",
                  "Data quality": " With a measure of how complete key records are.",
                  "Adoption and usage": " Broken down by team and role."},
}


def apply():
    pages = extras6c.apply()
    for page in pages:
        add = NUM_ADD.get(page["slug"], {})
        for s in page["sections"]:
            s["blocks"] = [("table", b[1], [[n, h, c + add.get(h, "")] for n, h, c in b[2]], b[3]) if b[0] == "table" and b[1] == ["", "Heading", "Copy"] else b for b in s["blocks"]]
    for page in pages:
        add = BEN_ADD.get(page["slug"], {})
        for s in page["sections"]:
            if s["h"].split(". ", 1)[1] == "Benefits":
                s["blocks"] = [("items", [(h, c + add.get(h, "")) for h, c in b[1]]) if b[0] == "items" else b for b in s["blocks"]]
    import integ_page
    integ_page.patch(pages)
    import assess_page
    if not any(p["slug"] == "assessment" for p in pages):
        pages.append(assess_page.page())
    import pages_new
    for np_ in pages_new.load():
        if not any(p["slug"] == np_["slug"] for p in pages):
            pages.append(np_)
    return pages
