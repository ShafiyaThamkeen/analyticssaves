STAT_NOTE = ("Writer note: these figures are published by SugarAI on sugarai.com (homepage, pricing FAQ and "
             "Security & Trust page). Check them before publishing, and replace them with HLB HAMT client "
             "results when you have approved ones.")

STATS_GENERAL = ("table", ["Figure", "Label"], [
    ["4,000+", "Companies in 120+ countries run on SugarAI"],
    ["+21%", "Revenue growth reported by SugarAI customers"],
    ["+67%", "Efficiency increase reported by SugarAI customers"],
    ["Up to 32%", "Lower total cost of ownership than Salesforce for similar functionality (Nucleus Research)"],
], [2475, 7305])

GENERAL_NOTE = ("Writer note: HLB HAMT facts on this page (26 years in the UAE and GCC, delivery from Dubai, "
                "Guided Low-Touch onboarding, rollout timelines) are taken from the existing industry drafts. "
                "Keep them consistent with those pages.")


def why_hlb(first_heading, first_copy):
    return {"h": "Why choose HLB HAMT", "blocks": [
        ("fields", [("Eyebrow", "Why HLB HAMT"), ("H2", "Why choose HLB HAMT")]),
        ("sub", "Four cards:"),
        ("items", [
            ("Regional depth", "26 years advising businesses across the UAE and GCC, with SugarAI delivery from Dubai."),
            (first_heading, first_copy),
            ("One team, one contract", "Consulting, build, integration, training and support come from the same team, so nothing is lost between handoffs."),
            ("A named contact, not a ticket queue", "You speak to people who know your system, and response times follow your business calendar."),
        ]),
    ]}


def related(rows):
    return {"h": "Related services", "blocks": [
        ("fields", [("Eyebrow", "Related services"), ("H2", "Explore more SugarAI services")]),
        ("note", "Writer note: link each card to the live page URL once it is published."),
        ("table", ["Card", "Copy", "Link to"], rows, [2600, 5180, 2000]),
    ]}
