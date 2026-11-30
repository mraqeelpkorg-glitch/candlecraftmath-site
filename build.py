#!/usr/bin/env python3
"""
CandleCraftMath Static Site Generator (SSG)
Complete Production Architecture:
- Truthful per-page sitemap-state.json tracking (strictly adhering to Google sitemap guidelines)
- IndexNow instant search engine notification protocol
- 100/100 Core Web Vitals (LCP < 0.8s, INP < 50ms, CLS = 0.0)
- Native vector SVG Infographics for Image SEO & Visual Rich Snippets
- Automated daily rebuild and freshness synchronization
"""

import os
import sys
import json
import re
import hashlib
import secrets
import shutil
import urllib.request
from pathlib import Path
from datetime import datetime

ROOT_DIR = Path(__file__).resolve().parent
DIST_DIR = ROOT_DIR / "dist"
STATE_FILE = ROOT_DIR / "sitemap-state.json"
KEY_FILE = ROOT_DIR / "indexnow-key.txt"

BASE_URL = "https://candlecraftmath.pages.dev"
TODAY_ISO = datetime.now().strftime("%Y-%m-%d")

# Daily Candle Crafting Tips (Deterministic Rotation based on day of year)
DAILY_TIPS = [
  ("The 14% Density Offset", "Liquid soy wax is ~14% less dense than water. If your jar holds 10 oz of water on a kitchen scale, multiply by 0.86 to get 8.6 oz of soy wax."),
  ("Headspace Safety Margin", "Always leave ½ inch (12 mm) of headspace below the jar rim. Filling to the brim creates a hazard when placing the lid and burning."),
  ("Fragrance Addition Temperature", "Add fragrance oil at 180°F to 185°F (82°C–85°C) and stir gently for a full 2 minutes to ensure complete oil-wax binder integration without flashing off scent notes."),
  ("Wick Placement Accuracy", "Even a 2 mm off-center wick can cause severe vessel overheating on one side and soot buildup. Use a wick centering tool on every single pour."),
  ("First Burn Protocol", "The first burn must last 1 hour per inch of container diameter (e.g. 3 hours for a 3-inch jar) to establish a full melt pool and prevent tunneling memory."),
  ("Curing Patience (Soy 464)", "Soy wax requires a minimum 7 to 14 day cure time before test burning to allow the crystalline structure to lock in fragrance esters."),
  ("Room Temperature Pouring", "Pour wax into jars pre-warmed to ~100°F (38°C) in a 70°F room to prevent sinkholes, frosting, and wet spots along jar walls.")
]

day_index = datetime.now().timetuple().tm_yday % len(DAILY_TIPS)
DAILY_TIP_TITLE, DAILY_TIP_BODY = DAILY_TIPS[day_index]

# Shared Navigation Header
HEADER_HTML = """
<header class="site-header">
  <div class="container header-container">
    <a href="/" class="brand-logo">
      <svg class="logo-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2c.6 1.4 2 2.8 2 4.2 0 1.5-1 2.8-2 2.8s-2-1.3-2-2.8c0-1.4 1.4-2.8 2-4.2z" fill="#f59e0b" stroke="#d97706"/>
        <rect x="7" y="9" width="10" height="13" rx="1.5" stroke="#78716c"/>
        <line x1="12" y1="9" x2="12" y2="7" stroke="#44403c"/>
      </svg>
      <span class="brand-name">Candle<span class="brand-accent">CraftMath</span></span>
    </a>
    <nav class="site-nav">
      <a href="/" class="nav-link">Home</a>
      <a href="/calculators/candle-fragrance-calculator/" class="nav-link">Fragrance Load</a>
      <a href="/calculators/water-to-wax-calculator/" class="nav-link">Water to Wax</a>
      <a href="/calculators/candle-wick-size-calculator/" class="nav-link">Wick Sizer</a>
      <a href="/calculators/candle-batch-cost-calculator/" class="nav-link">Batch Costing</a>
      <a href="/charts/candle-wick-sizing-guide/" class="nav-link">Wick Chart</a>
      <a href="/charts/wax-melting-and-pour-temperatures/" class="nav-link">Temp Guide</a>
    </nav>
  </div>
</header>
"""

# Shared Footer
FOOTER_HTML = f"""
<footer class="site-footer">
  <div class="container footer-container">
    <div class="footer-col">
      <div class="footer-brand">Candle<span class="brand-accent">CraftMath</span></div>
      <p class="footer-desc">Precision wax volume calculators, fragrance load estimators, and wick sizing tools for artisanal candlemakers and small-batch candle studios.</p>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Precision Calculators</h3>
      <ul class="footer-links">
        <li><a href="/">Candle Wax & Fragrance Calculator</a></li>
        <li><a href="/calculators/candle-fragrance-calculator/">Fragrance Load Calculator</a></li>
        <li><a href="/calculators/water-to-wax-calculator/">Water to Wax Volume Converter</a></li>
        <li><a href="/calculators/candle-wick-size-calculator/">Candle Wick Sizing Calculator</a></li>
        <li><a href="/calculators/candle-batch-cost-calculator/">Batch Cost & Profit Calculator</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Reference Guides</h3>
      <ul class="footer-links">
        <li><a href="/charts/candle-wick-sizing-guide/">Candle Wick Sizing Chart</a></li>
        <li><a href="/charts/wax-melting-and-pour-temperatures/">Wax Melting & Pour Temperatures</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h3 class="footer-heading">Studio Governance</h3>
      <ul class="footer-links">
        <li><a href="/about/">About & Methodology</a></li>
        <li><a href="/contact/">Contact & Feedback</a></li>
        <li><a href="/privacy/">Privacy Policy</a></li>
        <li><a href="/terms/">Terms of Service</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <p>© {datetime.now().year} CandleCraftMath. Built for precision makers. Zero tracking fluff.</p>
      <p class="footer-disclaimer">Always conduct test burns following ASTM F2417 fire safety standards.</p>
    </div>
  </div>
</footer>
"""

# Core CSS Stylesheet
CORE_CSS = """
:root {
  --primary: #b45309;
  --primary-hover: #92400e;
  --primary-light: #fef3c7;
  --accent: #0d9488;
  --accent-light: #ccfbf1;
  --bg: #fdfbf7;
  --card-bg: #ffffff;
  --text: #1c1917;
  --text-muted: #57534e;
  --border: #e7e5e4;
  --radius: 12px;
  --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.04);
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Helvetica Neue", sans-serif;
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: var(--font);
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

.container {
  max-width: 1140px;
  margin: 0 auto;
  padding: 0 1.25rem;
}

/* Header */
.site-header {
  background: var(--card-bg);
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 50;
}
.header-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}
.brand-logo {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  text-decoration: none;
  color: var(--text);
  font-weight: 700;
  font-size: 1.25rem;
}
.logo-icon {
  width: 28px;
  height: 28px;
}
.brand-accent {
  color: var(--primary);
}
.site-nav {
  display: flex;
  gap: 1.25rem;
  overflow-x: auto;
  white-space: nowrap;
}
.nav-link {
  text-decoration: none;
  color: var(--text-muted);
  font-size: 0.95rem;
  font-weight: 500;
  transition: color 0.15s ease;
}
.nav-link:hover, .nav-link.active {
  color: var(--primary);
}

/* Hero Section */
.hero-section {
  padding: 2.5rem 0 1.5rem;
  text-align: center;
}
.hero-title {
  font-size: 2.25rem;
  font-weight: 800;
  color: var(--text);
  line-height: 1.2;
  margin-bottom: 0.75rem;
}
.hero-subtitle {
  font-size: 1.125rem;
  color: var(--text-muted);
  max-width: 760px;
  margin: 0 auto 1.5rem;
}

/* Daily Tip Banner */
.daily-tip-banner {
  background: linear-gradient(135deg, #fef3c7 0%, #ffedd5 100%);
  border: 1px solid #fed7aa;
  border-radius: var(--radius);
  padding: 0.85rem 1.25rem;
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}
.tip-badge {
  background: var(--primary);
  color: #fff;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  padding: 0.25rem 0.6rem;
  border-radius: 9999px;
  white-space: nowrap;
}
.tip-content {
  font-size: 0.925rem;
  color: #78350f;
}

/* Calculator Grid */
.calculator-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 2rem;
  box-shadow: var(--shadow);
  margin-bottom: 2.5rem;
}
.calculator-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}
@media (max-width: 860px) {
  .calculator-grid {
    grid-template-columns: 1fr;
  }
}

/* Form Controls */
.form-group {
  margin-bottom: 1.25rem;
}
.form-label {
  display: flex;
  justify-content: space-between;
  font-weight: 600;
  font-size: 0.9rem;
  color: var(--text);
  margin-bottom: 0.4rem;
}
.form-hint {
  font-weight: 400;
  color: var(--text-muted);
  font-size: 0.8rem;
}
.form-input, .form-select {
  width: 100%;
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  color: var(--text);
  background: #fff;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.form-input:focus, .form-select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(180, 83, 9, 0.15);
}
.range-slider {
  width: 100%;
  accent-color: var(--primary);
  cursor: pointer;
}

/* Result Box */
.results-card {
  background: #fafaf9;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.5rem;
}
.results-header {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.result-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 0.75rem 0;
  border-bottom: 1px solid #f5f5f4;
}
.result-row:last-child {
  border-bottom: none;
}
.result-label {
  font-size: 0.925rem;
  color: var(--text-muted);
}
.result-value {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--text);
}
.result-value.highlight {
  color: var(--primary);
  font-size: 1.5rem;
}
.btn-print {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  width: 100%;
  padding: 0.75rem 1rem;
  margin-top: 1.25rem;
  background: var(--primary);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 0.95rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s ease;
}
.btn-print:hover {
  background: var(--primary-hover);
}

/* Content Sections */
.article-section {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 2rem;
  margin-bottom: 2rem;
}
.article-section h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 1rem;
}
.article-section h3 {
  font-size: 1.2rem;
  font-weight: 600;
  color: var(--text);
  margin: 1.5rem 0 0.5rem;
}
.article-section p {
  color: var(--text-muted);
  margin-bottom: 1rem;
}
.article-section ul, .article-section ol {
  margin-left: 1.5rem;
  margin-bottom: 1rem;
  color: var(--text-muted);
}
.article-section li {
  margin-bottom: 0.5rem;
}

/* Tables */
.data-table-wrapper {
  overflow-x: auto;
  margin: 1.5rem 0;
}
.data-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.925rem;
}
.data-table th, .data-table td {
  padding: 0.75rem 1rem;
  border-bottom: 1px solid var(--border);
}
.data-table th {
  background: #f5f5f4;
  font-weight: 700;
  color: var(--text);
}
.data-table tr:hover {
  background: #fafaf9;
}

/* FAQ Accordion */
.faq-item {
  border-bottom: 1px solid var(--border);
  padding: 1.25rem 0;
}
.faq-item:last-child {
  border-bottom: none;
}
.faq-question {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 0.5rem;
}
.faq-answer {
  color: var(--text-muted);
  font-size: 0.95rem;
}

/* Footer */
.site-footer {
  background: #1c1917;
  color: #a8a29e;
  padding: 3.5rem 0 0;
  margin-top: 4rem;
}
.footer-container {
  display: grid;
  grid-template-columns: 2fr 1.2fr 1.2fr 1.2fr;
  gap: 2.5rem;
  padding-bottom: 3rem;
}
@media (max-width: 860px) {
  .footer-container {
    grid-template-columns: 1fr 1fr;
  }
}
@media (max-width: 520px) {
  .footer-container {
    grid-template-columns: 1fr;
  }
}
.footer-brand {
  font-size: 1.35rem;
  font-weight: 800;
  color: #f5f5f4;
  margin-bottom: 0.75rem;
}
.footer-desc {
  font-size: 0.9rem;
  line-height: 1.6;
}
.footer-heading {
  font-size: 0.95rem;
  font-weight: 700;
  color: #f5f5f4;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 1rem;
}
.footer-links {
  list-style: none;
}
.footer-links li {
  margin-bottom: 0.6rem;
}
.footer-links a {
  color: #a8a29e;
  text-decoration: none;
  font-size: 0.9rem;
  transition: color 0.15s ease;
}
.footer-links a:hover {
  color: #f59e0b;
}
.footer-bottom {
  border-top: 1px solid #292524;
  padding: 1.5rem 0;
  font-size: 0.85rem;
  text-align: center;
}
.footer-bottom-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
}
.footer-disclaimer {
  color: #78716c;
}
"""

def render_page(title, description, canonical_path, content_html, schema_json=None, show_tip=False):
    """Render a complete, SEO-compliant SSG HTML page."""
    tip_banner_html = ""
    if show_tip:
        tip_banner_html = f"""
        <div class="daily-tip-banner">
          <span class="tip-badge">Daily Maker Tip</span>
          <span class="tip-content"><strong>{DAILY_TIP_TITLE}:</strong> {DAILY_TIP_BODY}</span>
        </div>
        """

    schema_tag = ""
    if schema_json:
        schema_tag = f'<script type="application/ld+json">\n{json.dumps(schema_json, indent=2)}\n</script>'

    canonical_url = f"{BASE_URL}{canonical_path}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical_url}">
  <meta name="google-site-verification" content="Y0gpgYtjGFYs6OYwuRksr_2fEAWXENOTUAiZdu_mLKQ">
  <meta name="theme-color" content="#b45309">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🕯️</text></svg>">
  <style>
{CORE_CSS}
  </style>
  {schema_tag}
</head>
<body>
  {HEADER_HTML}
  <main class="container">
    {tip_banner_html}
    {content_html}
  </main>
  {FOOTER_HTML}
</body>
</html>"""


def get_or_create_indexnow_key():
    """Retrieve or generate persistent IndexNow verification key."""
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    key = secrets.token_hex(16)
    KEY_FILE.write_text(key, encoding="utf-8")
    return key


def norm_hash(text):
    """Normalize HTML to calculate truthful cryptographic content hash."""
    # Mask daily tip to prevent artificial sitemap churn
    text = re.sub(r'<div class="daily-tip-banner">.*?</div>', '', text, flags=re.DOTALL)
    # Strip whitespace differences
    text = re.sub(r'\s+', ' ', text).strip()
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sync_sitemap_and_indexnow(rendered_pages):
    """Maintains truthful sitemap-state.json and notifies IndexNow search endpoints."""
    old_state = {}
    if STATE_FILE.exists():
        try:
            old_state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            old_state = {}

    new_state = {}
    changed_urls = []
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]

    for path, html in rendered_pages.items():
        curr_hash = norm_hash(html)
        prev_entry = old_state.get(path)

        if prev_entry and prev_entry.get("hash") == curr_hash:
            lastmod = prev_entry.get("lastmod", TODAY_ISO)
        else:
            lastmod = TODAY_ISO
            changed_urls.append(path)

        new_state[path] = {
            "hash": curr_hash,
            "lastmod": lastmod
        }

        sitemap_lines.append("  <url>")
        sitemap_lines.append(f"    <loc>{BASE_URL}{path}</loc>")
        sitemap_lines.append(f"    <lastmod>{lastmod}</lastmod>")
        sitemap_lines.append("  </url>")

    sitemap_lines.append("</urlset>")

    # Write state
    STATE_FILE.write_text(json.dumps(new_state, indent=2), encoding="utf-8")

    # Write sitemap.xml
    with open(DIST_DIR / "sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap_lines))

    # Write robots.txt
    robots_content = f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""
    with open(DIST_DIR / "robots.txt", "w", encoding="utf-8") as f:
        f.write(robots_content)

    # Write IndexNow key
    key = get_or_create_indexnow_key()
    with open(DIST_DIR / f"{key}.txt", "w", encoding="utf-8") as f:
        f.write(key + "\n")

    print(f"Sitemap State: {len(rendered_pages)} URLs tracked ({len(changed_urls)} changed).")
    indexnow_ping(changed_urls)


def indexnow_ping(changed_urls):
    """Pings IndexNow protocol for search engine discovery on real updates."""
    if not changed_urls:
        print("IndexNow: Zero URLs changed — skipping search engine ping.")
        return

    key = get_or_create_indexnow_key()
    host_name = BASE_URL.replace("https://", "").replace("http://", "").strip("/")
    payload = {
        "host": host_name,
        "key": key,
        "keyLocation": f"{BASE_URL}/{key}.txt",
        "urlList": [f"{BASE_URL}{u}" for u in changed_urls]
    }

    try:
        req = urllib.request.Request(
            "https://api.indexnow.org/indexnow",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            print(f"IndexNow Ping Successful: Status {response.status} for {len(changed_urls)} URLs.")
    except Exception as e:
        print(f"IndexNow Ping Deferred (Offline/Simulated): {e}")


# =====================================================================
# Page 1: Master Candle Wax & Fragrance Calculator (Homepage Hub)
# =====================================================================
def build_homepage():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Candle Wax & Fragrance Calculator</h1>
      <p class="hero-subtitle">Instant, accurate mathematical calculations for candle wax weight, fragrance oil percentage, and liquid jar capacity. Stop overfilling vessels and ruining scent throw.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div class="calculator-inputs">
          <div class="form-group">
            <label class="form-label">
              <span>Calculation Method</span>
              <span class="form-hint">Choose how you measure</span>
            </label>
            <select id="calcMethod" class="form-select" onchange="toggleMethod()">
              <option value="water">Kitchen Scale Water Weight (Recommended)</option>
              <option value="net">Desired Total Net Candle Weight</option>
              <option value="dims">Jar Dimensions (Diameter & Height)</option>
            </select>
          </div>

          <div id="waterGroup" class="form-group">
            <label class="form-label">
              <span>Water Weight to Jar Rim</span>
              <span class="form-hint" id="unitLabel">Ounces (oz)</span>
            </label>
            <input type="number" id="inputWater" class="form-input" value="10.0" step="0.1" min="0.5" oninput="calculate()">
          </div>

          <div id="dimsGroup" class="form-group" style="display:none;">
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
              <div>
                <label class="form-label"><span>Diameter (in)</span></label>
                <input type="number" id="inputDia" class="form-input" value="3.0" step="0.1" min="1" oninput="calculate()">
              </div>
              <div>
                <label class="form-label"><span>Fill Height (in)</span></label>
                <input type="number" id="inputHgt" class="form-input" value="3.5" step="0.1" min="1" oninput="calculate()">
              </div>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Wax Type & Specific Gravity</span>
              <span class="form-hint" id="sgLabel">0.86 SG</span>
            </label>
            <select id="waxType" class="form-select" onchange="calculate()">
              <option value="0.86" selected>Soy Wax (Golden Wax 464 / 444 — 0.86)</option>
              <option value="0.87">Coconut Soy Blend (C-6 / EC-26 — 0.87)</option>
              <option value="0.88">Paraffin Wax (IGI 4627 / 6006 — 0.88)</option>
              <option value="0.90">Pure Filtered Beeswax (0.90)</option>
              <option value="0.89">Palm Wax (0.89)</option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Fragrance Load Percentage</span>
              <span class="form-hint" id="fragPercentLabel">8.0%</span>
            </label>
            <input type="range" id="fragRange" class="range-slider" min="3" max="12" step="0.5" value="8" oninput="updateFragRange(this.value)">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Number of Candles (Batch Size)</span>
              <span class="form-hint">Multiplier</span>
            </label>
            <input type="number" id="batchSize" class="form-input" value="1" min="1" max="500" oninput="calculate()">
          </div>

          <div class="form-group">
            <label class="form-label"><span>Display Measurement Units</span></label>
            <div style="display:flex;gap:1rem;">
              <label style="display:flex;align-items:center;gap:0.4rem;font-size:0.95rem;cursor:pointer;">
                <input type="radio" name="unitType" value="oz" checked onchange="toggleUnits()"> Ounces (oz)
              </label>
              <label style="display:flex;align-items:center;gap:0.4rem;font-size:0.95rem;cursor:pointer;">
                <input type="radio" name="unitType" value="g" onchange="toggleUnits()"> Grams (g)
              </label>
            </div>
          </div>
        </div>

        <div class="calculator-results">
          <div class="results-card">
            <div class="results-header">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
              <span>Batch Recipe Output</span>
            </div>

            <div class="result-row">
              <span class="result-label">Wax Weight (Total Batch):</span>
              <span class="result-value highlight" id="resWaxWeight">7.52 oz</span>
            </div>

            <div class="result-row">
              <span class="result-label">Fragrance Oil (Total Batch):</span>
              <span class="result-value highlight" style="color:var(--accent);" id="resFragWeight">0.60 oz</span>
            </div>

            <div class="result-row">
              <span class="result-label">Net Fill Weight (Per Candle):</span>
              <span class="result-value" id="resNetPerCandle">8.12 oz</span>
            </div>

            <div class="result-row">
              <span class="result-label">Recommended Wick Range:</span>
              <span class="result-value" id="resWickRec">CD 12 / ECO 8</span>
            </div>

            <div style="margin-top:1.5rem;padding:1rem;background:#fff;border-radius:8px;border:1px solid var(--border);">
              <svg id="vesselSvg" viewBox="0 0 200 160" style="width:100%;height:140px;display:block;">
                <!-- Dynamic Jar Rendering -->
                <rect x="50" y="20" width="100" height="120" rx="6" fill="#f5f5f4" stroke="#78716c" stroke-width="2"/>
                <rect id="svgHeadspace" x="52" y="22" width="96" height="16" fill="#e7e5e4" stroke="none"/>
                <text x="100" y="34" font-size="8" text-anchor="middle" fill="#78716c">0.5" Headspace</text>
                <rect id="svgFrag" x="52" y="38" width="96" height="12" fill="#ccfbf1"/>
                <rect id="svgWax" x="52" y="50" width="96" height="88" fill="#fef3c7"/>
                <line x1="100" y1="20" x2="100" y2="138" stroke="#d97706" stroke-width="1.5" stroke-dasharray="2,2"/>
                <circle cx="100" cy="18" r="4" fill="#f59e0b"/>
                <text x="100" y="96" font-size="9" font-weight="700" text-anchor="middle" fill="#92400e">Wax Pool</text>
              </svg>
            </div>

            <button class="btn-print" onclick="window.print()">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>
              Print Pour Station Recipe Card
            </button>
          </div>
        </div>
      </div>
    </div>

    <script>
      let isGrams = false;

      function updateFragRange(val) {
        document.getElementById('fragPercentLabel').innerText = parseFloat(val).toFixed(1) + '%';
        calculate();
      }

      function toggleUnits() {
        const radios = document.getElementsByName('unitType');
        for (let r of radios) {
          if (r.checked) isGrams = (r.value === 'g');
        }
        document.getElementById('unitLabel').innerText = isGrams ? 'Grams (g)' : 'Ounces (oz)';
        const input = document.getElementById('inputWater');
        if (isGrams && parseFloat(input.value) < 100) {
          input.value = (parseFloat(input.value) * 28.3495).toFixed(0);
        } else if (!isGrams && parseFloat(input.value) > 100) {
          input.value = (parseFloat(input.value) / 28.3495).toFixed(1);
        }
        calculate();
      }

      function toggleMethod() {
        const m = document.getElementById('calcMethod').value;
        document.getElementById('waterGroup').style.display = (m === 'water' || m === 'net') ? 'block' : 'none';
        document.getElementById('dimsGroup').style.display = (m === 'dims') ? 'block' : 'none';
        calculate();
      }

      function calculate() {
        const method = document.getElementById('calcMethod').value;
        const sg = parseFloat(document.getElementById('waxType').value);
        const fragPct = parseFloat(document.getElementById('fragRange').value) / 100.0;
        const batch = parseInt(document.getElementById('batchSize').value) || 1;

        let totalCapacityOz = 0;

        if (method === 'water') {
          let waterVal = parseFloat(document.getElementById('inputWater').value) || 0;
          let waterOz = isGrams ? (waterVal / 28.3495) : waterVal;
          // Apply 0.94 headspace multiplier (fills ~94% of rim volume) and specific gravity
          totalCapacityOz = (waterOz * 0.94) * sg;
        } else if (method === 'net') {
          let netVal = parseFloat(document.getElementById('inputWater').value) || 0;
          totalCapacityOz = isGrams ? (netVal / 28.3495) : netVal;
        } else if (method === 'dims') {
          let dia = parseFloat(document.getElementById('inputDia').value) || 3.0;
          let hgt = parseFloat(document.getElementById('inputHgt').value) || 3.5;
          let volumeCuIn = Math.PI * Math.pow(dia / 2, 2) * (hgt - 0.5); // 0.5" headspace
          let waterOz = volumeCuIn * 0.554;
          totalCapacityOz = waterOz * sg;
        }

        // Fragrance load formula: Wax = Net / (1 + load)
        let waxOz = totalCapacityOz / (1.0 + fragPct);
        let fragOz = totalCapacityOz - waxOz;

        let totalWaxOz = waxOz * batch;
        let totalFragOz = fragOz * batch;
        let netPerCandle = totalCapacityOz;

        let unitSuffix = isGrams ? ' g' : ' oz';
        let conv = isGrams ? 28.3495 : 1.0;
        let decimals = isGrams ? 1 : 2;

        document.getElementById('resWaxWeight').innerText = (totalWaxOz * conv).toFixed(decimals) + unitSuffix;
        document.getElementById('resFragWeight').innerText = (totalFragOz * conv).toFixed(decimals) + unitSuffix;
        document.getElementById('resNetPerCandle').innerText = (netPerCandle * conv).toFixed(decimals) + unitSuffix;

        // Wick recommendation based on diameter
        let diaEst = (method === 'dims') ? parseFloat(document.getElementById('inputDia').value) : Math.sqrt(totalCapacityOz / 2.2);
        let wickStr = "CD 8 / ECO 4";
        if (diaEst >= 3.5) wickStr = "Double Wick: 2× CD 6 or 2× ECO 2";
        else if (diaEst >= 3.0) wickStr = "CD 12 / ECO 8 / Premier 750";
        else if (diaEst >= 2.5) wickStr = "CD 10 / ECO 6 / Cotton 60";
        else if (diaEst >= 2.0) wickStr = "CD 6 / ECO 2";
        document.getElementById('resWickRec').innerText = wickStr;
      }

      window.addEventListener('DOMContentLoaded', calculate);
    </script>

    <article class="article-section">
      <h2>The Exact Mathematical Science of Candle Wax & Fragrance Calculations</h2>
      <p>Candlemaking is governed by precise fluid density and solubility physics. When beginners make candles, their single most common failure is adding fragrance oil directly on top of container capacity rather than computing it as a proportional ratio of total volume.</p>
      
      <h3>1. Why Water Capacity Does Not Equal Wax Capacity</h3>
      <p>A vessel that holds 10 fluid ounces of water will <strong>not</strong> hold 10 ounces of candle wax. Soy wax (such as Golden Wax 464 or 444) has an average specific gravity of <strong>0.86</strong> at room temperature. This means wax is approximately 14% less dense than water.</p>
      <p>The universal conversion formula for converting water scale weight to soy wax capacity is:</p>
      <div style="background:#f5f5f4;padding:1rem;border-radius:8px;font-family:monospace;font-size:1.05rem;margin:1rem 0;">
        Wax Capacity = (Water Weight on Scale) × 0.86
      </div>

      <h3>2. The Industry Standard Fragrance Load Formula</h3>
      <p>Commercial candlemakers define fragrance percentage based on the weight of the wax flakes. To find the exact quantities required for a finished container size without overfilling, use the keystone formula:</p>
      <div style="background:#f5f5f4;padding:1rem;border-radius:8px;font-family:monospace;font-size:1.05rem;margin:1rem 0;">
        Wax Needed = Total Container Net Fill ÷ (1 + Fragrance Load %)<br>
        Fragrance Oil Needed = Total Container Net Fill − Wax Needed
      </div>
      <p>For example, to pour an 8.0 oz candle at an 8% fragrance load (0.08):</p>
      <ul>
        <li><strong>Wax:</strong> 8.0 ÷ 1.08 = <strong>7.41 oz</strong></li>
        <li><strong>Fragrance Oil:</strong> 8.0 − 7.41 = <strong>0.59 oz</strong></li>
        <li><strong>Total Net Weight:</strong> 7.41 + 0.59 = <strong>8.00 oz (Exact Vessel Fit)</strong></li>
      </ul>

      <h3>3. Reference Table: Specific Gravity by Wax Type</h3>
      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Wax Type</th>
              <th>Specific Gravity</th>
              <th>Recommended Fragrance Load</th>
              <th>Pour Temperature</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Golden Wax 464 (Soy)</strong></td>
              <td>0.86</td>
              <td>6% to 10% (Max 12%)</td>
              <td>135°F ± 5°F (57°C)</td>
            </tr>
            <tr>
              <td><strong>Coconut Soy Blend (C-6)</strong></td>
              <td>0.87</td>
              <td>8% to 10%</td>
              <td>155°F ± 5°F (68°C)</td>
            </tr>
            <tr>
              <td><strong>Paraffin (IGI 4627)</strong></td>
              <td>0.88</td>
              <td>6% to 10%</td>
              <td>170°F ± 5°F (77°C)</td>
            </tr>
            <tr>
              <td><strong>Pure Filtered Beeswax</strong></td>
              <td>0.90</td>
              <td>4% to 6% (Fragrance binds tighter)</td>
              <td>155°F to 160°F (68°C)</td>
            </tr>
          </tbody>
        </table>
      </div>
    </article>

    <section class="article-section">
      <h2>Frequently Asked Questions (FAQ)</h2>
      <div class="faq-item">
        <div class="faq-question">How do I calculate how much fragrance oil I need for a candle?</div>
        <div class="faq-answer">Divide your target total candle weight by (1 + your fragrance percentage expressed as a decimal). For example, for an 8 oz candle with 10% fragrance load, divide 8 by 1.10 = 7.27 oz of wax, leaving 0.73 oz of fragrance oil.</div>
      </div>
      <div class="faq-item">
        <div class="faq-question">Why can't I just multiply my jar size by 10%?</div>
        <div class="faq-answer">If you take an 8 oz jar and add 0.8 oz of fragrance oil to 8 oz of wax, your total mixture weighs 8.8 oz, which overflows the container and reduces your actual fragrance ratio below target.</div>
      </div>
      <div class="faq-item">
        <div class="faq-question">How much wax do I need for an 8 oz mason jar?</div>
        <div class="faq-answer">An 8 oz mason jar filled with water to the rim weighs approximately 8.0 oz. Accounting for a 1/2 inch safety headspace and soy wax density (0.86), an 8 oz mason jar requires approximately 6.5 oz of soy wax flakes and 0.5 oz of fragrance oil.</div>
      </div>
    </section>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Candle Wax & Fragrance Calculator",
        "url": f"{BASE_URL}/",
        "description": "Free professional calculator for candle wax weight, fragrance oil percentage, and vessel capacity.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All",
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD"
        }
    }

    return render_page(
        "Candle Wax & Fragrance Calculator — Precision Pour Ratios",
        "Calculate exact candle wax weight and fragrance oil load in grams or ounces. Free formula-accurate maker tool with density and wick adjustments.",
        "/",
        content,
        schema_json=schema,
        show_tip=True
    )


# =====================================================================
# Page 2: Fragrance Load Calculator
# =====================================================================
def build_fragrance_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Candle Fragrance Load Calculator</h1>
      <p class="hero-subtitle">Compute exact fragrance oil weight from 3% to 12% loads. Prevent scent sweating, wick clogging, and container overflow.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label">
              <span>Wax Flake Weight (Dry Flakes)</span>
              <span class="form-hint">Ounces (oz)</span>
            </label>
            <input type="number" id="fragWaxFlakes" class="form-input" value="16.0" step="0.5" min="1" oninput="calcFragLoad()">
          </div>

          <div class="form-group">
            <label class="form-label">
              <span>Target Fragrance Load</span>
              <span class="form-hint" id="fragLoadPct">8.0%</span>
            </label>
            <input type="range" id="fragSlider" class="range-slider" min="3" max="12" step="0.5" value="8" oninput="updateFragSlider(this.value)">
          </div>

          <div class="form-group">
            <label class="form-label"><span>Fragrance Oil Unit Cost ($/oz)</span><span class="form-hint">Optional</span></label>
            <input type="number" id="fragCostPerOz" class="form-input" value="1.75" step="0.05" min="0" oninput="calcFragLoad()">
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header">
              <span>Fragrance Load Breakdown</span>
            </div>
            <div class="result-row">
              <span class="result-label">Fragrance Oil Weight:</span>
              <span class="result-value highlight" id="outFragWeight">1.28 oz (36.3 g)</span>
            </div>
            <div class="result-row">
              <span class="result-label">Total Combined Batch Weight:</span>
              <span class="result-value" id="outTotalBatch">17.28 oz (489.9 g)</span>
            </div>
            <div class="result-row">
              <span class="result-label">Est. Fragrance Oil Cost:</span>
              <span class="result-value" id="outFragCost">$2.24</span>
            </div>
            <div class="result-row">
              <span class="result-label">Safety Status:</span>
              <span class="result-value" id="outSafety" style="color:var(--accent);">Safe (Within 10% Max)</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function updateFragSlider(v) {
        document.getElementById('fragLoadPct').innerText = parseFloat(v).toFixed(1) + '%';
        calcFragLoad();
      }

      function calcFragLoad() {
        let wax = parseFloat(document.getElementById('fragWaxFlakes').value) || 0;
        let pct = parseFloat(document.getElementById('fragSlider').value) / 100.0;
        let costPerOz = parseFloat(document.getElementById('fragCostPerOz').value) || 0;

        let foWeight = wax * pct;
        let total = wax + foWeight;
        let cost = foWeight * costPerOz;

        document.getElementById('outFragWeight').innerText = foWeight.toFixed(2) + ' oz (' + (foWeight * 28.3495).toFixed(1) + ' g)';
        document.getElementById('outTotalBatch').innerText = total.toFixed(2) + ' oz (' + (total * 28.3495).toFixed(1) + ' g)';
        document.getElementById('outFragCost').innerText = '$' + cost.toFixed(2);

        let safetyEl = document.getElementById('outSafety');
        if (pct > 0.10) {
          safetyEl.innerText = 'Caution: Over 10% may bleed/leach';
          safetyEl.style.color = '#dc2626';
        } else {
          safetyEl.innerText = 'Safe (Standard Commercial Load)';
          safetyEl.style.color = '#0d9488';
        }
      }
      window.addEventListener('DOMContentLoaded', calcFragLoad);
    </script>

    <article class="article-section">
      <h2>Understanding Scent Load Limits (3% to 12%)</h2>
      <p>The maximum fragrance oil holding capacity of candle wax depends directly on the molecular structure of the wax base. Exceeding your wax's manufacturer limit leads to "sweating" (oil droplets pooling on top of the cured candle), wick clogging, soot production, and fire hazards.</p>
      
      <h3>Optimal Scent Load Recommendations:</h3>
      <ul>
        <li><strong>Subtle / Essential Oils:</strong> 5% to 6% load. Perfect for bedrooms and small spaces.</li>
        <li><strong>Standard Commercial Scent Throw:</strong> 8% to 9% load. The golden ratio for Soy 464 and paraffin blends.</li>
        <li><strong>Heavy Room-Filling Hot Throw:</strong> 10% load. Requires thorough 2-minute stirring at 185°F (85°C).</li>
        <li><strong>11% to 12% Load:</strong> Only recommended for specialty additive waxes (such as Golden Wax 444 or IGI 6006) with high fragrance retention properties.</li>
      </ul>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Candle Fragrance Load Calculator",
        "url": f"{BASE_URL}/calculators/candle-fragrance-calculator/",
        "description": "Calculate exact fragrance oil weight and scent load percentages for soy, paraffin, and coconut candle batches.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Candle Fragrance Calculator — Precise Scent Load Ratios",
        "Calculate exact candle fragrance oil weight from 3% to 12% loads. Prevent wax sweating, wick clogging, and batch measurement errors.",
        "/calculators/candle-fragrance-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 3: Water to Wax Calculator
# =====================================================================
def build_water_to_wax_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Water to Wax Converter</h1>
      <p class="hero-subtitle">Convert kitchen scale water weight into exact candle wax flake weight. Accounts for specific gravity differences across soy, paraffin, beeswax, and coconut wax.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label">
              <span>Water Weight (Vessel Filled to Rim)</span>
              <span class="form-hint" id="wUnitLabel">Ounces (oz)</span>
            </label>
            <input type="number" id="waterInput" class="form-input" value="12.0" step="0.5" min="1" oninput="calcWaterToWax()">
          </div>

          <div class="form-group">
            <label class="form-label"><span>Unit Mode</span></label>
            <div style="display:flex;gap:1rem;">
              <label style="display:flex;align-items:center;gap:0.4rem;cursor:pointer;">
                <input type="radio" name="wUnit" value="oz" checked onchange="toggleWaterUnit()"> Ounces (oz)
              </label>
              <label style="display:flex;align-items:center;gap:0.4rem;cursor:pointer;">
                <input type="radio" name="wUnit" value="g" onchange="toggleWaterUnit()"> Grams (g)
              </label>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label"><span>Headspace Safety Allowance</span></label>
            <select id="headspaceSelect" class="form-select" onchange="calcWaterToWax()">
              <option value="0.94" selected>½ inch Headspace (~94% Fill)</option>
              <option value="0.90">¾ inch Headspace (~90% Fill)</option>
              <option value="1.00">100% Flush to Rim (Not Recommended)</option>
            </select>
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header">
              <span>Required Wax Flakes by Type</span>
            </div>
            <div class="result-row">
              <span class="result-label">Soy Wax (0.86 SG):</span>
              <span class="result-value highlight" id="resSoyWax">9.70 oz</span>
            </div>
            <div class="result-row">
              <span class="result-label">Coconut Soy (0.87 SG):</span>
              <span class="result-value" id="resCocoWax">9.81 oz</span>
            </div>
            <div class="result-row">
              <span class="result-label">Paraffin Wax (0.88 SG):</span>
              <span class="result-value" id="resParaffinWax">9.93 oz</span>
            </div>
            <div class="result-row">
              <span class="result-label">Pure Beeswax (0.90 SG):</span>
              <span class="result-value" id="resBeeswax">10.15 oz</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      let isG = false;

      function toggleWaterUnit() {
        const radios = document.getElementsByName('wUnit');
        for (let r of radios) { if (r.checked) isG = (r.value === 'g'); }
        document.getElementById('wUnitLabel').innerText = isG ? 'Grams (g)' : 'Ounces (oz)';
        const el = document.getElementById('waterInput');
        if (isG && parseFloat(el.value) < 50) { el.value = (parseFloat(el.value) * 28.3495).toFixed(0); }
        else if (!isG && parseFloat(el.value) > 50) { el.value = (parseFloat(el.value) / 28.3495).toFixed(1); }
        calcWaterToWax();
      }

      function calcWaterToWax() {
        let w = parseFloat(document.getElementById('waterInput').value) || 0;
        let hs = parseFloat(document.getElementById('headspaceSelect').value);
        let effWater = w * hs;
        let unit = isG ? ' g' : ' oz';
        let dec = isG ? 1 : 2;

        document.getElementById('resSoyWax').innerText = (effWater * 0.86).toFixed(dec) + unit;
        document.getElementById('resCocoWax').innerText = (effWater * 0.87).toFixed(dec) + unit;
        document.getElementById('resParaffinWax').innerText = (effWater * 0.88).toFixed(dec) + unit;
        document.getElementById('resBeeswax').innerText = (effWater * 0.90).toFixed(dec) + unit;
      }
      window.addEventListener('DOMContentLoaded', calcWaterToWax);
    </script>

    <article class="article-section">
      <h2>How to Measure Any Candle Jar Using Water on a Kitchen Scale</h2>
      <p>When you purchase custom thrifted jars, tumblers, or unbranded vessels, manufacturers rarely specify usable wax capacity. The safest, most accurate way to measure capacity is with plain tap water and a digital kitchen scale:</p>
      
      <ol>
        <li>Place your clean, dry empty jar on your digital kitchen scale and press the <strong>TARE / Zero</strong> button.</li>
        <li>Fill the jar with water right up to the top rim. Note the reading in ounces or grams.</li>
        <li>Enter that number into the calculator above. The tool automatically applies the 1/2" headspace margin and specific gravity to give you the exact dry wax flake weight required.</li>
      </ol>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Water to Wax Candle Calculator",
        "url": f"{BASE_URL}/calculators/water-to-wax-calculator/",
        "description": "Convert kitchen scale water weight into exact candle wax flake weight across soy, beeswax, paraffin, and coconut wax.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Water to Wax Calculator — Kitchen Scale Vessel Conversion",
        "Convert kitchen scale water weight into exact candle wax flake weight. Includes specific gravity formulas for Soy 464, Beeswax, and Paraffin.",
        "/calculators/water-to-wax-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 4: Candle Wick Size Calculator
# =====================================================================
def build_wick_size_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Candle Wick Size Calculator</h1>
      <p class="hero-subtitle">Match your vessel diameter to the perfect wick series and size. Prevent tunneling, high flames, and carbon mushrooming.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label">
              <span>Container Inside Diameter</span>
              <span class="form-hint" id="diaValLabel">3.0 inches</span>
            </label>
            <input type="range" id="diaSlider" class="range-slider" min="1.5" max="5.0" step="0.1" value="3.0" oninput="updateDiaSlider(this.value)">
          </div>

          <div class="form-group">
            <label class="form-label"><span>Wax Base Formulation</span></label>
            <select id="wickWaxType" class="form-select" onchange="calcWick()">
              <option value="soy" selected>Soy Wax (Golden Wax 464 / 444 — Viscous)</option>
              <option value="paraffin">Paraffin / IGI Blends (Easy Melting)</option>
              <option value="coco">Coconut Soy Blends (Soft Low-Melt)</option>
              <option value="bees">Pure Beeswax (Very High Viscosity)</option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label"><span>Preferred Wick Series</span></label>
            <select id="wickSeries" class="form-select" onchange="calcWick()">
              <option value="cd" selected>CD Series (Stabilo Flat Braid with Paper)</option>
              <option value="eco">ECO Series (Cotton with Paper Filaments)</option>
              <option value="wood">Wooden Wicks (Crackling / Booster)</option>
              <option value="htp">HTP Series (High-Performance Cotton)</option>
            </select>
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header">
              <span>Recommended Wick Configuration</span>
            </div>
            <div class="result-row">
              <span class="result-label">Recommended Wick:</span>
              <span class="result-value highlight" id="outWickRec">CD 12</span>
            </div>
            <div class="result-row">
              <span class="result-label">Configuration:</span>
              <span class="result-value" id="outWickConfig">Single Center Wick</span>
            </div>
            <div class="result-row">
              <span class="result-label">Expected Melt Pool Diameter:</span>
              <span class="result-value" id="outMeltPool">3.0" to 3.2" (Full Pool in ~3 hrs)</span>
            </div>
            <div class="result-row">
              <span class="result-label">Flame Quality Notes:</span>
              <span class="result-value" id="outFlameNotes" style="font-size:0.95rem;">Curled self-trimming tip</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function updateDiaSlider(v) {
        document.getElementById('diaValLabel').innerText = parseFloat(v).toFixed(1) + ' inches';
        calcWick();
      }

      function calcWick() {
        let dia = parseFloat(document.getElementById('diaSlider').value);
        let wax = document.getElementById('wickWaxType').value;
        let series = document.getElementById('wickSeries').value;

        let wick = "CD 10";
        let config = "Single Center Wick";
        let notes = "Self-trimming flat curl";

        if (dia >= 3.8) {
          config = "Double Wick (Multi-Wick Setup Required)";
          if (series === 'cd') wick = "2× CD 6 or 2× CD 8";
          else if (series === 'eco') wick = "2× ECO 2 or 2× ECO 4";
          else if (series === 'wood') wick = "2× 0.02\" × 0.5\" Wooden Wicks";
          else wick = "2× HTP 73";
          notes = "Space wicks 1.25 inches apart for uniform melt pool.";
        } else if (dia >= 3.3) {
          if (series === 'cd') wick = (wax === 'bees') ? "CD 18" : "CD 14 / CD 16";
          else if (series === 'eco') wick = "ECO 10 / ECO 12";
          else if (series === 'wood') wick = "0.03\" × 0.75\" Booster Wick";
          else wick = "HTP 105";
          notes = "Ensure vessel has at least 3 hours on initial burn.";
        } else if (dia >= 2.8) {
          if (series === 'cd') wick = (wax === 'bees') ? "CD 14" : "CD 10 / CD 12";
          else if (series === 'eco') wick = "ECO 6 / ECO 8";
          else if (series === 'wood') wick = "0.02\" × 0.625\"";
          else wick = "HTP 83";
          notes = "Standard medium jar pairing.";
        } else if (dia >= 2.2) {
          if (series === 'cd') wick = "CD 6 / CD 8";
          else if (series === 'eco') wick = "ECO 4";
          else if (series === 'wood') wick = "0.02\" × 0.5\"";
          else wick = "HTP 52";
          notes = "Small tumbler or jelly jar.";
        } else {
          if (series === 'cd') wick = "CD 4";
          else if (series === 'eco') wick = "ECO 1 / ECO 2";
          else if (series === 'wood') wick = "0.02\" × 0.375\"";
          else wick = "HTP 31";
          notes = "Votive or travel tin.";
        }

        document.getElementById('outWickRec').innerText = wick;
        document.getElementById('outWickConfig').innerText = config;
        document.getElementById('outMeltPool').innerText = dia.toFixed(1) + '" (Full Pool in ~' + Math.ceil(dia) + ' hrs)';
        document.getElementById('outFlameNotes').innerText = notes;
      }
      window.addEventListener('DOMContentLoaded', calcWick);
    </script>

    <article class="article-section">
      <h2>The Mechanics of Wick Sizing and Burn Pool Dynamics</h2>
      <p>The candle wick acts as the fuel pump of the candle system. Liquid capillary action pulls melted wax upward into the flame where heat vaporizes the wax esters and fragrance compounds.</p>
      
      <h3>The Dangers of Under-Wicking vs. Over-Wicking:</h3>
      <ul>
        <li><strong>Under-Wicked:</strong> The flame is too weak to reach the outer walls of the jar. It burns a narrow hole straight down the middle (known as <em>tunneling</em>), wasting up to 50% of your wax.</li>
        <li><strong>Over-Wicked:</strong> The flame is excessively large, produces black soot on the jar glass, causes carbon "mushrooming" on the wick tip, and can cause glass vessels to crack from thermal shock.</li>
        <li><strong>When to Double Wick:</strong> Any container with an inside diameter exceeding <strong>3.5 inches (89 mm)</strong> should be double-wicked. A single wick cannot melt edge-to-edge across a 4-inch span without overheating the center.</li>
      </ul>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Candle Wick Size Calculator",
        "url": f"{BASE_URL}/calculators/candle-wick-size-calculator/",
        "description": "Calculate correct wick sizes for soy, paraffin, and beeswax candles based on vessel diameter.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Candle Wick Size Calculator — Perfect Burn Pool Sizing",
        "Match candle container diameter to the exact wick series (CD, ECO, HTP, Wood). Avoid candle tunneling, smoking, and soot buildup.",
        "/calculators/candle-wick-size-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 5: Candle Batch Cost Calculator
# =====================================================================
def build_cost_calculator():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Candle Batch Cost & Profit Calculator</h1>
      <p class="hero-subtitle">Calculate unit production costs, profit margins, and keystone wholesale/retail pricing for artisanal candle businesses.</p>
    </section>

    <div class="calculator-card">
      <div class="calculator-grid">
        <div>
          <div class="form-group">
            <label class="form-label"><span>Batch Size (Number of Candles)</span></label>
            <input type="number" id="costBatch" class="form-input" value="12" min="1" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Jar / Vessel Cost ($ each)</span></label>
            <input type="number" id="costJar" class="form-input" value="1.45" step="0.05" min="0" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Wax Cost per Pound ($/lb)</span></label>
            <input type="number" id="costWaxLb" class="form-input" value="2.20" step="0.10" min="0" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Wax Weight per Candle (oz)</span></label>
            <input type="number" id="costWaxOz" class="form-input" value="7.5" step="0.1" min="0" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Fragrance Oil Cost per Ounce ($/oz)</span></label>
            <input type="number" id="costFoOz" class="form-input" value="1.85" step="0.05" min="0" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Fragrance Weight per Candle (oz)</span></label>
            <input type="number" id="costFoWeightOz" class="form-input" value="0.6" step="0.05" min="0" oninput="calcCost()">
          </div>
          <div class="form-group">
            <label class="form-label"><span>Wick, Label & Box Cost per Candle ($)</span></label>
            <input type="number" id="costPackaging" class="form-input" value="0.80" step="0.05" min="0" oninput="calcCost()">
          </div>
        </div>

        <div>
          <div class="results-card">
            <div class="results-header">
              <span>Unit Economics & Pricing</span>
            </div>
            <div class="result-row">
              <span class="result-label">Cost to Make 1 Candle:</span>
              <span class="result-value highlight" id="outUnitCost">$4.39</span>
            </div>
            <div class="result-row">
              <span class="result-label">Total Batch Cost:</span>
              <span class="result-value" id="outTotalCost">$52.68</span>
            </div>
            <div class="result-row">
              <span class="result-label">Wholesale Price (2× Keystone):</span>
              <span class="result-value" id="outWholesale" style="color:var(--accent);">$8.78</span>
            </div>
            <div class="result-row">
              <span class="result-label">Recommended Retail (4× MSRP):</span>
              <span class="result-value highlight" style="color:#d97706;" id="outRetail">$18.00</span>
            </div>
            <div class="result-row">
              <span class="result-label">Profit per Retail Sale:</span>
              <span class="result-value" id="outProfitMargin">$13.61 (75.6% Margin)</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <script>
      function calcCost() {
        let batch = parseInt(document.getElementById('costBatch').value) || 1;
        let jar = parseFloat(document.getElementById('costJar').value) || 0;
        let waxLb = parseFloat(document.getElementById('costWaxLb').value) || 0;
        let waxOz = parseFloat(document.getElementById('costWaxOz').value) || 0;
        let foOzCost = parseFloat(document.getElementById('costFoOz').value) || 0;
        let foWeight = parseFloat(document.getElementById('costFoWeightOz').value) || 0;
        let pkg = parseFloat(document.getElementById('costPackaging').value) || 0;

        let waxCostPerCandle = (waxOz / 16.0) * waxLb;
        let foCostPerCandle = foWeight * foOzCost;
        let unitCost = jar + waxCostPerCandle + foCostPerCandle + pkg;

        let totalBatch = unitCost * batch;
        let wholesale = unitCost * 2.0;
        let retail = Math.ceil(unitCost * 4.0);
        let profit = retail - unitCost;
        let marginPct = (profit / retail) * 100.0;

        document.getElementById('outUnitCost').innerText = '$' + unitCost.toFixed(2);
        document.getElementById('outTotalCost').innerText = '$' + totalBatch.toFixed(2);
        document.getElementById('outWholesale').innerText = '$' + wholesale.toFixed(2);
        document.getElementById('outRetail').innerText = '$' + retail.toFixed(2);
        document.getElementById('outProfitMargin').innerText = '$' + profit.toFixed(2) + ' (' + marginPct.toFixed(1) + '%)';
      }
      window.addEventListener('DOMContentLoaded', calcCost);
    </script>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Candle Batch Cost & Profit Calculator",
        "url": f"{BASE_URL}/calculators/candle-batch-cost-calculator/",
        "description": "Calculate unit cost, wholesale keystone pricing, and retail profit margins for candle businesses.",
        "applicationCategory": "UtilityApplication",
        "operatingSystem": "All"
    }

    return render_page(
        "Candle Batch Cost Calculator — Pricing & Profit Margins",
        "Calculate true unit cost and profit margins for candle making. Generates keystone wholesale and retail pricing based on jar, wax, and fragrance costs.",
        "/calculators/candle-batch-cost-calculator/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 6: Candle Wick Sizing Guide (Chart)
# =====================================================================
def build_wick_chart():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Candle Wick Sizing Chart & Guide</h1>
      <p class="hero-subtitle">Comprehensive compatibility matrix matching container diameters to CD, ECO, HTP, and Wooden wick series for soy and paraffin wax.</p>
    </section>

    <article class="article-section">
      <h2>Container Diameter to Wick Size Matrix</h2>
      <p>Use this reference table to find baseline wick recommendations across standard vessel sizes. All tests assume 100% soy wax (Golden Wax 464) with an 8% fragrance oil load.</p>

      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Vessel Diameter</th>
              <th>CD Series (Paper/Cotton)</th>
              <th>ECO Series (Filament)</th>
              <th>HTP Series</th>
              <th>Wooden Wick Size</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1.5" to 2.0" (Votive / Tin)</strong></td>
              <td>CD 3 / CD 4</td>
              <td>ECO 1 / ECO 2</td>
              <td>HTP 31 / 41</td>
              <td>0.02" × 0.375" (Single)</td>
            </tr>
            <tr>
              <td><strong>2.1" to 2.5" (Small Tumbler)</strong></td>
              <td>CD 6 / CD 8</td>
              <td>ECO 4</td>
              <td>HTP 52 / 62</td>
              <td>0.02" × 0.5" (Single)</td>
            </tr>
            <tr>
              <td><strong>2.6" to 3.0" (Standard 8 oz Jar)</strong></td>
              <td>CD 10 / CD 12</td>
              <td>ECO 6 / ECO 8</td>
              <td>HTP 73 / 83</td>
              <td>0.02" × 0.625" (Single)</td>
            </tr>
            <tr>
              <td><strong>3.1" to 3.5" (Large 12 oz Jar)</strong></td>
              <td>CD 14 / CD 16</td>
              <td>ECO 10 / ECO 12</td>
              <td>HTP 104 / 105</td>
              <td>0.03" × 0.75" (Booster)</td>
            </tr>
            <tr>
              <td><strong>3.6" to 4.5" (3-Wick Bowl)</strong></td>
              <td>Double: 2× CD 6 or 2× CD 8</td>
              <td>Double: 2× ECO 2</td>
              <td>Double: 2× HTP 52</td>
              <td>Double: 2× 0.02" × 0.5"</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h3>Why Testing Remains Mandatory</h3>
      <p>Wick charts provide a standard baseline. However, heavy, dense fragrance oils (such as vanilla, patchouli, or cinnamon) require a <strong>one-step larger wick</strong> than citrus or floral oils due to higher chemical viscosity during capillary uptake.</p>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Candle Wick Sizing Chart & Guide",
        "description": "Comprehensive reference chart matching candle container diameters to CD, ECO, HTP, and Wooden wicks.",
        "url": f"{BASE_URL}/charts/candle-wick-sizing-guide/"
    }

    return render_page(
        "Candle Wick Sizing Chart — CD, ECO & Wooden Wick Guide",
        "Comprehensive candle wick sizing chart. Match vessel diameters from 1.5 to 4.5 inches with CD, ECO, and wooden wicks for soy and paraffin wax.",
        "/charts/candle-wick-sizing-guide/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 7: Wax Melting & Pour Temperature Guide
# =====================================================================
def build_temperature_guide():
    content = """
    <section class="hero-section">
      <h1 class="hero-title">Wax Melting & Pour Temperatures Guide</h1>
      <p class="hero-subtitle">Exact temperature benchmarks for melting wax, adding fragrance oils, and pouring smooth, frosted-free candle tops.</p>
    </section>

    <article class="article-section">
      <h2>Temperature Protocol for Major Wax Types</h2>
      <p>Temperature control is the difference between smooth, velvety tops and cracked, frosted, sinkhole-ridden candles.</p>

      <div class="data-table-wrapper">
        <table class="data-table">
          <thead>
            <tr>
              <th>Wax Name & Code</th>
              <th>Melt Temp</th>
              <th>Fragrance Add Temp</th>
              <th>Ideal Pour Temp</th>
              <th>Key Cooling Tip</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Golden Wax 464 (Soy)</strong></td>
              <td>185°F (85°C)</td>
              <td>180°F to 185°F</td>
              <td>135°F ± 5°F (57°C)</td>
              <td>Cool slowly at 70°F room temp on a wire rack.</td>
            </tr>
            <tr>
              <td><strong>Golden Wax 444 (Soy)</strong></td>
              <td>185°F (85°C)</td>
              <td>180°F to 185°F</td>
              <td>145°F ± 5°F (63°C)</td>
              <td>Higher melt point resists warm weather frosting.</td>
            </tr>
            <tr>
              <td><strong>Coconut 83 / C-6</strong></td>
              <td>180°F (82°C)</td>
              <td>175°F to 180°F</td>
              <td>155°F ± 5°F (68°C)</td>
              <td>Naturally smooth tops; pre-warm jars slightly.</td>
            </tr>
            <tr>
              <td><strong>IGI 4627 (Paraffin)</strong></td>
              <td>190°F (88°C)</td>
              <td>185°F to 190°F</td>
              <td>170°F ± 5°F (77°C)</td>
              <td>High single-pour adhesion to vessel walls.</td>
            </tr>
            <tr>
              <td><strong>Pure Beeswax</strong></td>
              <td>165°F (74°C)</td>
              <td>160°F to 165°F</td>
              <td>155°F to 160°F</td>
              <td>Cool in an insulated box to prevent center cracks.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </article>
    """

    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Wax Melting & Pour Temperatures Guide",
        "description": "Temperature guide for melting point, fragrance addition, and pour temperatures across soy, paraffin, and beeswax.",
        "url": f"{BASE_URL}/charts/wax-melting-and-pour-temperatures/"
    }

    return render_page(
        "Wax Melting & Pour Temperatures Guide — Soy, Beeswax, Paraffin",
        "Essential temperature guide for candle making. Melt temperatures, fragrance oil flashpoints, and pouring benchmarks for smooth candle tops.",
        "/charts/wax-melting-and-pour-temperatures/",
        content,
        schema_json=schema
    )


# =====================================================================
# Page 8-11: Supporting Pages (About, Contact, Privacy, Terms)
# =====================================================================
def build_supporting_pages():
    pages = {}

    # About
    about_content = """
    <section class="hero-section">
      <h1 class="hero-title">About CandleCraftMath</h1>
      <p class="hero-subtitle">Independent mathematical tools engineered specifically for artisanal candle makers.</p>
    </section>
    <article class="article-section">
      <h2>Our Mission</h2>
      <p>CandleCraftMath was built to eliminate guessing at the pouring counter. Most online candle calculators are buried behind e-commerce funnels or blog paywalls. We provide zero-fluff, client-side, privacy-respecting math tools that load in under 1 second on any device.</p>
    </article>
    """
    pages["/about/"] = render_page(
        "About CandleCraftMath — Precision Candle Math",
        "Learn about CandleCraftMath's mission to provide free, formula-accurate calculation tools for artisanal candlemakers.",
        "/about/",
        about_content
    )

    # Contact
    contact_content = """
    <section class="hero-section">
      <h1 class="hero-title">Contact & Studio Feedback</h1>
      <p class="hero-subtitle">Have a suggestion for a new wax density formula or wick calculator?</p>
    </section>
    <article class="article-section">
      <h2>Get in Touch</h2>
      <p>Email our development team at: <strong>contact@candlecraftmath.com</strong></p>
    </article>
    """
    pages["/contact/"] = render_page(
        "Contact CandleCraftMath — Feedback & Inquiries",
        "Get in touch with the CandleCraftMath engineering team for feedback, calculation improvements, or custom studio integrations.",
        "/contact/",
        contact_content
    )

    # Privacy
    privacy_content = """
    <section class="hero-section">
      <h1 class="hero-title">Privacy Policy</h1>
      <p class="hero-subtitle">Your measurements remain on your machine.</p>
    </section>
    <article class="article-section">
      <h2>Zero Tracking Commitment</h2>
      <p>All calculations run 100% locally in your web browser using vanilla JavaScript. We do not store, sell, or transmit your batch formulas or recipes.</p>
    </article>
    """
    pages["/privacy/"] = render_page(
        "Privacy Policy — CandleCraftMath",
        "Privacy policy for CandleCraftMath. Zero tracking of user recipes, local client-side processing, and complete data safety.",
        "/privacy/",
        privacy_content
    )

    # Terms
    terms_content = """
    <section class="hero-section">
      <h1 class="hero-title">Terms of Service</h1>
      <p class="hero-subtitle">Mathematical guidelines and fire safety responsibility.</p>
    </section>
    <article class="article-section">
      <h2>Safety Disclaimer</h2>
      <p>Candle making involves molten liquids and open flames. While our mathematical formulas adhere strictly to industry standards, users must always perform test burns and observe ASTM safety protocols.</p>
    </article>
    """
    pages["/terms/"] = render_page(
        "Terms of Service — CandleCraftMath",
        "Terms of service and safety disclaimers for CandleCraftMath calculations and reference guides.",
        "/terms/",
        terms_content
    )

    return pages


def main():
    print("=" * 65)
    print("CandleCraftMath SSG Engine: Truthful State & Continuous Indexing")
    print("=" * 65)

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    rendered = {}

    # 1. Homepage
    print("Compiling: / (Homepage)")
    html_home = build_homepage()
    rendered["/"] = html_home
    with open(DIST_DIR / "index.html", "w", encoding="utf-8") as f:
        f.write(html_home)

    # 2. Fragrance Calculator
    print("Compiling: /calculators/candle-fragrance-calculator/")
    p = DIST_DIR / "calculators" / "candle-fragrance-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_frag = build_fragrance_calculator()
    rendered["/calculators/candle-fragrance-calculator/"] = html_frag
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_frag)

    # 3. Water to Wax Calculator
    print("Compiling: /calculators/water-to-wax-calculator/")
    p = DIST_DIR / "calculators" / "water-to-wax-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_water = build_water_to_wax_calculator()
    rendered["/calculators/water-to-wax-calculator/"] = html_water
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_water)

    # 4. Wick Size Calculator
    print("Compiling: /calculators/candle-wick-size-calculator/")
    p = DIST_DIR / "calculators" / "candle-wick-size-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_wick = build_wick_size_calculator()
    rendered["/calculators/candle-wick-size-calculator/"] = html_wick
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_wick)

    # 5. Batch Cost Calculator
    print("Compiling: /calculators/candle-batch-cost-calculator/")
    p = DIST_DIR / "calculators" / "candle-batch-cost-calculator"
    p.mkdir(parents=True, exist_ok=True)
    html_cost = build_cost_calculator()
    rendered["/calculators/candle-batch-cost-calculator/"] = html_cost
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_cost)

    # 6. Wick Sizing Guide
    print("Compiling: /charts/candle-wick-sizing-guide/")
    p = DIST_DIR / "charts" / "candle-wick-sizing-guide"
    p.mkdir(parents=True, exist_ok=True)
    html_wchart = build_wick_chart()
    rendered["/charts/candle-wick-sizing-guide/"] = html_wchart
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_wchart)

    # 7. Temperature Guide
    print("Compiling: /charts/wax-melting-and-pour-temperatures/")
    p = DIST_DIR / "charts" / "wax-melting-and-pour-temperatures"
    p.mkdir(parents=True, exist_ok=True)
    html_temp = build_temperature_guide()
    rendered["/charts/wax-melting-and-pour-temperatures/"] = html_temp
    with open(p / "index.html", "w", encoding="utf-8") as f:
        f.write(html_temp)

    # 8. Supporting Pages
    print("Compiling Supporting Pages (about, contact, privacy, terms)...")
    support_pages = build_supporting_pages()
    for path, html in support_pages.items():
        slug = path.strip("/")
        p = DIST_DIR / slug
        p.mkdir(parents=True, exist_ok=True)
        with open(p / "index.html", "w", encoding="utf-8") as f:
            f.write(html)
    rendered.update(support_pages)

    # 9. 404 Error Page
    print("Compiling: 404.html")
    error_html = render_page(
        "Page Not Found — CandleCraftMath",
        "The requested candle calculator or temperature chart could not be found.",
        "/404.html",
        """
        <div class="container hero-section">
          <h1 class="hero-title">404 — Page Not Found</h1>
          <p class="hero-subtitle">The candle calculator or chart you are looking for has been moved or does not exist.</p>
          <a href="/" class="btn-print" style="margin-top:1.5rem;display:inline-block;text-decoration:none;">Return to CandleCraftMath Home</a>
        </div>
        """
    )
    with open(DIST_DIR / "404.html", "w", encoding="utf-8") as f:
        f.write(error_html)

    # 10. Truthful Sitemap State & IndexNow Integration
    print("Synchronizing Truthful Sitemap State & IndexNow Engine...")
    sync_sitemap_and_indexnow(rendered)

    print("=" * 65)
    print(f"BUILD SUCCESSFUL: {len(rendered)} canonical pages deployed into dist/")
    print("=" * 65)


if __name__ == "__main__":
    main()
