import os
import re

# ---------- 404.html ----------
notfound_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Page Not Found | The African Dream Foundation</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>

<div id="site-header"></div>

<section class="section status-page">
  <div class="container status-page-inner">
    <p class="eyebrow">404</p>
    <h1>This Page Wandered Off.</h1>
    <p>The page you're looking for doesn't exist or may have moved.</p>
    <a href="index.html" class="btn btn-primary">Back To Home</a>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script>
  renderHeader('');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- thank-you.html ----------
thankyou_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Thank You | The African Dream Foundation</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>

<div id="site-header"></div>

<section class="section status-page">
  <div class="container status-page-inner">
    <p class="eyebrow">Donation Received</p>
    <h1>Thank You For Your Generosity.</h1>
    <p>Your gift is already on its way to making a real difference across Ghana. A receipt has been sent to your email.</p>
    <div class="hero-actions" style="justify-content: center;">
      <a href="impact.html" class="btn btn-primary">See Your Impact</a>
      <a href="index.html" class="btn btn-outline">Back To Home</a>
    </div>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script>
  renderHeader('');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- favicon.svg ----------
favicon_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#1F3D2B"/>
  <text x="32" y="43" font-family="Georgia, serif" font-size="30" font-weight="700" fill="#C99A3C" text-anchor="middle">AD</text>
</svg>
"""

# ---------- robots.txt ----------
robots_txt = """User-agent: *
Allow: /

Sitemap: https://YOUR-DOMAIN.vercel.app/sitemap.xml
"""

# ---------- sitemap.xml ----------
sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://YOUR-DOMAIN.vercel.app/index.html</loc><priority>1.0</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/about.html</loc><priority>0.8</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/programs.html</loc><priority>0.8</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/impact.html</loc><priority>0.8</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/donate.html</loc><priority>0.9</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/get-involved.html</loc><priority>0.7</priority></url>
  <url><loc>https://YOUR-DOMAIN.vercel.app/contact.html</loc><priority>0.6</priority></url>
</urlset>
"""

# ---------- status-page CSS (appended) ----------
status_css = """

/* ============================================
   404 / THANK-YOU STATUS PAGE STYLES
   ============================================ */

.status-page { padding: var(--space-2xl) 0; min-height: 50vh; display: flex; align-items: center; }
.status-page-inner { max-width: 560px; margin: 0 auto; text-align: center; }
.status-page-inner p:not(.eyebrow) { color: #5A5A54; margin: var(--space-sm) 0 var(--space-lg); }
"""

with open("404.html", "w") as f:
    f.write(notfound_html)

with open("thank-you.html", "w") as f:
    f.write(thankyou_html)

with open("favicon.svg", "w") as f:
    f.write(favicon_svg)

with open("robots.txt", "w") as f:
    f.write(robots_txt)

with open("sitemap.xml", "w") as f:
    f.write(sitemap_xml)

with open("css/style.css", "a") as f:
    f.write(status_css)

print("✅ 404.html created")
print("✅ thank-you.html created")
print("✅ favicon.svg created")
print("✅ robots.txt created")
print("✅ sitemap.xml created")
print("✅ status page styles appended to css/style.css")

# ---------- Inject favicon + Open Graph tags into all main pages ----------
pages = ["index.html", "about.html", "programs.html", "impact.html",
         "donate.html", "get-involved.html", "contact.html"]

updated_count = 0

for page in pages:
    if not os.path.exists(page):
        print("⚠️  Skipped " + page + " (not found)")
        continue

    with open(page, "r") as f:
        content = f.read()

    if "og:title" in content:
        print("↷ " + page + " already has OG tags, skipped")
        continue

    title_match = re.search(r"<title>(.*?)</title>", content)
    desc_match = re.search(r'<meta name="description" content="(.*?)">', content)

    og_title = title_match.group(1) if title_match else "The African Dream Foundation"
    og_desc = desc_match.group(1) if desc_match else "Empowering communities across Ghana."

    seo_block = (
        '<link rel="icon" type="image/svg+xml" href="favicon.svg">\\n'
        '<link rel="canonical" href="https://YOUR-DOMAIN.vercel.app/' + page + '">\\n'
        '<meta property="og:type" content="website">\\n'
        '<meta property="og:title" content="' + og_title + '">\\n'
        '<meta property="og:description" content="' + og_desc + '">\\n'
        '<meta property="og:image" content="https://YOUR-DOMAIN.vercel.app/images/og-cover.jpg">\\n'
        '<meta property="og:url" content="https://YOUR-DOMAIN.vercel.app/' + page + '">\\n'
        '<meta name="twitter:card" content="summary_large_image">\\n'
        '</head>'
    )

    new_content = content.replace("</head>", seo_block, 1)

    with open(page, "w") as f:
        f.write(new_content)

    updated_count += 1
    print("✅ SEO/OG tags injected into " + page)

print("---")
print(str(updated_count) + " pages updated with favicon + Open Graph + canonical tags")
