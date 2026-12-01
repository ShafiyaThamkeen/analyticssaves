# SugarAI sub-pages for hlbhamt.com

Content for HLB HAMT's SugarAI service, feature and industry sub-pages. Each page is a Word doc in the
format of `SugarAI CRM - Pharma .docx`, with an HTML preview in the hlbhamt.com SugarAI page style.
Finished service pages live in `Service Pages/<page>/` (docx, HTML, images).

## Plugins: use all of them on every page

Run this workflow for every new or revised page, and say which skill was used at each step:

1. **Brand Voice** (`brand-voice:*`): build the HLB HAMT voice guide once from the live hlbhamt.com
   SugarAI pages, keep it in the repo, and apply it (`brand-voice:enforce-voice`) to every draft.
2. **Website Copywriting & Positioning** (`copywriting-kit:*`): `landing-page-copy` for new drafts,
   `copy-diagnose` then `copy-edit` on existing drafts, and `copy-proof-check` on every figure and claim.
3. **Marketing** (`marketing:*`): `seo-audit` against the DM team's keywords and competitor pages,
   and `brand-review` before handing a page over.
4. **SEO Writers** (`seo-writers:*`): use the audits that fit a web page (`audit-tone-honesty`,
   `audit-useful-action`, `audit-paragraph-structure`, `audit-eeat`). Use the full article workflow
   for blog or long-form pages.

If a plugin's connector is not signed in (for example Ahrefs or Similarweb), say so and carry on
with web search.

## Content rules from the reviewer

- 1300–1400 words per page. FAQ is always the last section.
- Layout follows the existing hlbhamt.com SugarAI pages. No "Who we serve", "Regional fit",
  "Let's connect" or page-metadata footer sections.
- No competitor names in the hero, the meta description or the stat rows. Keep them only in body
  sections such as "Systems we migrate from".
- No client names anywhere. Describe the business type and what it did, such as "A building
  products manufacturer, after...".
- Every figure must be positive, short and easy to understand. No problem-framed survey stats, no
  jargon such as "sales plays", and no long timeframes that make the work sound slow.
- Each Proven figure and each customer appears on one page only.
- Cover only features available today, with no roadmap items. Don't mention Sugar Cloud in
  on-premise AI limits. Never call the CRM assessment "free". HLB HAMT is an Elite SugarAI partner.
- Use stats without source credits. Don't use internal-only documents, such as the Sugar Sales
  Academy deck or the Global Partner Campaign Toolkit.
- Use the DM team's keyword map for each page, plus supporting SEO terms.
- When changing one page, rebuild only that page. Don't rebuild the zip unless asked.
