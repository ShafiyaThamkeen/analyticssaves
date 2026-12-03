"""Third pass: targeted expansions so each page lands in 1,300-1,400 words."""
import extras6b

# text appended to item copy, keyed by item heading
ITEM_ADD = {
 "consulting": {
   "Account-centric data": " Accounts, contacts and orders need to connect for the AI to see the whole relationship.",
 },
 "support": {
   "Data feeds monitored": " Gaps are caught early and fixed.",
   "Recommendation reviews": " Anything off-target is tuned or reported.",
   "Performance and data reviews": " Each review ends with a short action list.",
   "Adoption tracking": " Managers get a simple view of who is using what.",
 },
 "training": {
   "Act on Smart Prompts": " Sellers learn why each recommendation appears and how to respond.",
   "Ask Sugar Cube": " We practise the questions sellers ask most before a call.",
   "Prepare meetings in minutes": " Preparation that used to take much longer is done before the meeting.",
   "Capture on the go": " Notes are filed to the right account and meeting automatically.",
 },
 "customization": {
   "Core records kept standard": " Custom data is added around them, not in place of them.",
   "Data linked to accounts": " Nothing sits in an isolated table.",
   "Automate before code": " Admins can see and change the logic themselves.",
   "Release-ready": " We test customizations against each new release.",
 },
 "integration": {
   "Invoices and credit status": " Sellers know where an account stands before they quote.",
   "Emails and transcripts": " No more searching inboxes before a call.",
 },
 "health-check": {
   "Data completeness": " We measure it field by field.",
   "ERP signals": " If not, we show what connecting it would unlock.",
   "Adoption baseline": " We report usage by team and role.",
 },
}

# text appended to the "What happens" cell of process rows, keyed by step name
STEP_ADD = {
 "support": {"Resolve and improve": " Urgent issues come first.", "Review": " Usually monthly or quarterly."},
 "training": {"Prepare": " Exercises use records your teams recognise.", "Support": " Champions handle everyday questions.", "Measure": " Results are shared with managers."},
 "customization": {"Build": " You see progress at each sprint demo.", "Test": " Issues are fixed before release."},
 "integration": {"Test": " Errors are logged and handled.", "Design": " Security and access rules are set too."},
 "health-check": {"System review": " We look at how SugarAI is set up, not just what it contains.", "User interviews": " We ask what helps, what slows them down and what they avoid.", "Analysis": " Each finding links to evidence."},
}

TABLE_ROWS = {
 "customization": ("Pitfall", [["Customizing too early", "Teams use the standard system first, then we customize what's really needed."],
                               ["Losing track of changes", "A change log records what was changed, when and why."]]),
 "health-check": ("What you notice", [["Data nobody trusts", "Data quality, duplicates and missing fields."]]),
 "integration": ("Question", [["How are errors handled?", "Shows whether failed records are caught or lost."]]),
}

FAQ_ADD = {
 "customization": ("Do you document customizations?", "Yes. Every change is specified, tested and recorded, so your team and any future partner can maintain it."),
 "health-check": ("Is the audit independent?", "Yes. Findings are based on evidence from your system, data and users, drawing on HLB HAMT's audit background."),
 "training": ("Can training be split across locations?", "Yes. Teams in different offices or countries can be trained separately, on site or online."),
}

INTRO_ADD = {
 "customization": {"Why customization": " Most needs are met with configuration and add-ons; code is the last resort."},
 "health-check": {"Why audit your CRM": " The result is a short list of actions, ranked by impact."},
 "training": {"Why training matters": " That's why we train every role, not just sellers."},
}


def apply():
    pages = extras6b.apply()
    for page in pages:
        slug = page["slug"]
        for s in page["sections"]:
            for i, b in enumerate(s["blocks"]):
                if b[0] == "items":
                    add = ITEM_ADD.get(slug, {})
                    s["blocks"][i] = ("items", [(h, c + add.get(h, "")) for h, c in b[1]])
                elif b[0] == "table" and b[1][:2] == ["Step", "What happens"]:
                    add = STEP_ADD.get(slug, {})
                    s["blocks"][i] = ("table", b[1], [[r[0], r[1] + add.get(r[0][3:], ""), *r[2:]] for r in b[2]], b[3])
                elif b[0] == "table" and slug in TABLE_ROWS and b[1][0] == TABLE_ROWS[slug][0]:
                    s["blocks"][i] = ("table", b[1], b[2] + TABLE_ROWS[slug][1], b[3])
                elif b[0] == "faq" and slug in FAQ_ADD:
                    q = list(b[1]); q.insert(len(q) - 1, FAQ_ADD[slug]); s["blocks"][i] = ("faq", q)
                elif b[0] == "fields":
                    fd = dict(b[1]); eb = fd.get("Eyebrow")
                    if eb in INTRO_ADD.get(slug, {}):
                        s["blocks"][i] = ("fields", [(k, v + INTRO_ADD[slug][eb] if k == "Intro" else v) for k, v in b[1]])
    return pages
