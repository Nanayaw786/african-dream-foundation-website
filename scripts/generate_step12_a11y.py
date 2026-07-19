import os
import re

pages = ["index.html", "about.html", "programs.html", "impact.html",
         "donate.html", "get-involved.html", "contact.html",
         "404.html", "thank-you.html"]

updated = 0

for page in pages:
    if not os.path.exists(page):
        continue
    with open(page, "r") as f:
        content = f.read()

    original = content

    # 1. Add a skip-to-content link right after <body>
    if "skip-link" not in content:
        content = content.replace(
            "<body>",
            '<body>\n\n<a href="#main-content" class="skip-link">Skip to main content</a>',
            1
        )

    # 2. Tag the first <section> after the header div as the main landmark
    #    (only if not already tagged)
    if 'id="main-content"' not in content:
        content = re.sub(
            r'(<div id="site-header"></div>\s*)\n(<section)',
            r'\1\n<main id="main-content">\n\2',
            content,
            count=1
        )
        # Close </main> right before the footer div
        content = content.replace(
            '<div id="site-footer"></div>',
            '</main>\n\n<div id="site-footer"></div>',
            1
        )

    if content != original:
        with open(page, "w") as f:
            f.write(content)
        updated += 1
        print("✅ Accessibility landmarks added to " + page)
    else:
        print("↷ " + page + " unchanged (already had landmarks or pattern not found)")

print("--- " + str(updated) + " pages updated ---")

# ---------- Accessibility CSS: skip link, focus states, contrast fix ----------
a11y_css = """

/* ============================================
   ACCESSIBILITY: skip link, focus states
   ============================================ */

.skip-link {
  position: absolute;
  top: -60px;
  left: var(--space-sm);
  background: var(--color-forest);
  color: var(--color-white);
  padding: 0.8rem 1.2rem;
  border-radius: 6px;
  z-index: 2000;
  font-weight: 600;
  transition: top 0.2s ease;
}
.skip-link:focus {
  top: var(--space-sm);
}

/* Visible focus outline for keyboard navigation, all interactive elements */
a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible {
  outline: 3px solid var(--color-gold);
  outline-offset: 2px;
}

/* Ensure nav-toggle and social icons have visible focus even with custom shapes */
.nav-toggle:focus-visible,
.social-links a:focus-visible {
  outline: 3px solid var(--color-gold);
  outline-offset: 3px;
  border-radius: 4px;
}
"""

with open("css/style.css", "a") as f:
    f.write(a11y_css)

print("✅ Accessibility CSS (skip link + focus states) appended to css/style.css")
