# Product Requirements Document (PRD) — CandleCraftMath

**Project:** CandleCraftMath — Precision Candle Wax, Fragrance Load & Wick Sizing Suite  
**Repository:** `candlecraftmath-site`  
**Operating System:** [Google SEO Agent Operating System](https://github.com/mraqeelpkorg-glitch/google-seo-agent-operating-system)  
**Evidence Standard:** Strict Tagging (`[GOOGLE-DOCUMENTED]`, `[THIRD-PARTY-DATA]`, `[SERP-OBSERVATION]`)  
**Deployment Target:** Cloudflare Pages (Production SSG)  

---

## 1. Executive Summary & Problem Definition

### 1.1 The Maker Math Crisis
Candle making is an exact physical chemistry discipline. Beginners and small-batch indie candlemakers routinely ruin batches due to two fatal calculation errors (`[SERP-OBSERVATION]` from `r/candlemaking` and candlemaking forums):
1. **The Fragrance Load Overflow Fallacy:** Makers add fragrance oil *on top* of the container volume rather than calculating it as a percentage of the total wax + oil formula. This causes jars to overflow or wax to pool improperly.
2. **Water vs. Wax Density Discrepancy:** Liquid wax has a specific gravity lower than water ($\sim 0.86$ for soy wax). Measuring a vessel's capacity with water and pouring that exact weight in wax results in a 14% underfill.
3. **Improper Wick Sizing:** Under-wicked candles tunnel down the center; over-wicked candles produce dangerous high flames, excess soot, and overheat vessels.

### 1.2 Search Landscape & Market Opportunity
A live audit using Ahrefs (`[THIRD-PARTY-DATA]`, RankyTools Session, Nov 2026) verified an aggregate search demand of **~7,500+ monthly searches** with an ultra-low average Keyword Difficulty of **KD 2.3**:
* `candle wax calculator`: **KD 2**, US 1,000/mo (Forecast 1,800), Global 1,100, TP 450, CPC $0.45.
* `candle calculator`: **KD 2**, US 600/mo (Forecast 1,200), Global 900, TP 300, CPC $0.50.
* `candle fragrance calculator`: **KD 4**, US 450/mo (Forecast 755), Global 600, TP 350.
* `candle wick sizing chart`: **KD 5**, US 400/mo (Forecast 650), Global 500, TP 400.
* `fragrance load calculator`: **KD 3**, US 250/mo (Forecast 378), Global 300, TP 400, CPC $1.10.
* `what is the melting point of candle wax`: **KD 1**, US 100/mo, TP 120.

The dominant independent ranking competitor (`candlewaxcalculator.com`) operates with an authority of only **DR 8** and has only 3 active URLs (`[SERP-OBSERVATION]`). They have zero interactive SVG tools, no water-to-wax kitchen scale calculator, and no batch costing tool.

---

## 2. Core Architectural Principles (`[GOOGLE-DOCUMENTED]`)

1. **Server-Side Rendered (SSG) First:**
   * 100% of HTML, semantic text, and initial tool views are baked during build time.
   * Googlebot receives complete content in the initial HTTP 200 payload without queueing for headless browser execution.
2. **Above-the-Fold People-First Utility:**
   * In compliance with Google's Helpful Content and Page Experience guidelines, the interactive tool appears directly at the top of the viewport (`0px to 600px`). No 2,000-word introductory fluff.
3. **Truthful Lastmod & Norm-Hash Protocol:**
   * Sitemaps never emit false updates. Daily tips are isolated and stripped during hash normalization (`norm_hash`), guaranteeing `lastmod` only advances when factual mathematical content changes.
4. **Zero-Weight Vector Infographics:**
   * Dynamic container fill lines and wick burn pool schematics are rendered via pure SVG. 0 HTTP requests, 100/100 Core Web Vitals, 0 CLS.
5. **Rigorous Schema Integration:**
   * Validated `WebApplication`, `FAQPage`, and `BreadcrumbList` JSON-LD on all tool and reference pages.

---

## 3. Mathematical Foundations

### 3.1 Water-to-Wax Vessel Capacity
To determine wax capacity using a kitchen scale:
$$\text{Wax Weight} = \text{Water Weight} \times \text{Specific Gravity}$$
* **Soy Wax (Golden Wax 464 / 444):** Specific Gravity = $0.86$
* **Coconut Soy (C-6 / EC-26):** Specific Gravity = $0.87$
* **Paraffin (IGI 4627 / 6006):** Specific Gravity = $0.88$
* **Beeswax (Pure Filtered):** Specific Gravity = $0.90$
* **Palm Wax:** Specific Gravity = $0.89$

### 3.2 The Exact Fragrance Load Formula
Given a target total vessel net fill weight $W_{\text{net}}$ and desired fragrance percentage $L$ (expressed as a decimal, e.g., $0.08$ for 8%):
$$\text{Wax Weight} = \frac{W_{\text{net}}}{1 + L}$$
$$\text{Fragrance Oil Weight} = W_{\text{net}} - \text{Wax Weight} = \text{Wax Weight} \times L$$

*Example:* For an 8 oz net fill at 10% fragrance load:
$$\text{Wax Weight} = \frac{8}{1 + 0.10} = \frac{8}{1.10} = 7.273\text{ oz}$$
$$\text{Fragrance Oil} = 8 - 7.273 = 0.727\text{ oz}$$

### 3.3 Batch Production Costing
$$\text{Unit Cost} = C_{\text{jar}} + (W_{\text{wax, oz}} \times P_{\text{wax, oz}}) + (W_{\text{FO, oz}} \times P_{\text{FO, oz}}) + C_{\text{wick}} + C_{\text{label}} + C_{\text{packaging}}$$
$$\text{Wholesale (Keystone 2\times)} = \text{Unit Cost} \times 2$$
$$\text{MSRP (Retail 4\times)} = \text{Unit Cost} \times 4$$

---

## 4. Site Architecture & URL Mapping

| URL Slug | Page Type | Primary Target Keyword | Ahrefs KD | Monthly US Vol |
|---|---|---|---|---|
| `/` | Master Suite Hub | `candle wax calculator`, `candle calculator` | KD 2 | 1,600 / mo |
| `/calculators/candle-fragrance-calculator/` | Exact Tool | `candle fragrance calculator`, `fragrance load calculator` | KD 4 | 700 / mo |
| `/calculators/water-to-wax-calculator/` | Conversion Tool | `water to wax calculator`, `water to wax conversion` | KD 1 | 400 / mo |
| `/calculators/candle-wick-size-calculator/` | Sizing Tool | `candle wick size calculator`, `what size wick for candle` | KD 4 | 350 / mo |
| `/calculators/candle-batch-cost-calculator/` | Business Tool | `candle making cost calculator`, `candle pricing calculator` | KD 2 | 200 / mo |
| `/charts/candle-wick-sizing-guide/` | Reference Guide | `candle wick sizing chart`, `candle wick size chart` | KD 4 | 800 / mo |
| `/charts/wax-melting-and-pour-temperatures/` | Reference Guide | `what is the melting point of candle wax`, `wax melting temperature chart` | KD 1 | 350 / mo |

---

## 5. Automated SEO Quality Gates

Following the **Google SEO Agent Operating System**, any deployment must pass 100% of tests in `tests/test_seo_gates.py`:
1. **Gate 1: Canonical Accuracy** — All canonical links match `https://candlecraftmath.pages.dev/` with exact trailing slashes.
2. **Gate 2: Title & Meta Character Limits** — Titles between 35 and 65 chars; meta descriptions between 120 and 160 chars.
3. **Gate 3: JSON-LD Schema Validation** — Valid `@context`, `@type`, and mandatory fields for `WebApplication` and `FAQPage`.
4. **Gate 4: Mobile Viewport & Heading Hierarchy** — Proper single `H1`, ordered `H2`/`H3`, viewport meta tags present.
5. **Gate 5: Truthful Lastmod Enforcement** — `norm_hash` ensures identical content does not mutate `sitemap-state.json`.
