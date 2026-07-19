import os

pages = ["index.html", "about.html", "programs.html", "impact.html",
         "donate.html", "get-involved.html", "contact.html"]

# ---------- FIX 1: strip stray literal backslash-n sequences ----------
fixed_count = 0
for page in pages:
    if not os.path.exists(page):
        continue
    with open(page, "r") as f:
        content = f.read()

    if "\\n" in content:
        content = content.replace("\\n", "\n")
        with open(page, "w") as f:
            f.write(content)
        fixed_count += 1
        print("✅ Fixed stray text bug in " + page)
    else:
        print("↷ " + page + " already clean")

print("---")
print(str(fixed_count) + " pages fixed")

# ---------- FIX 2: widen hero text (remove max-width constraint) ----------
hero_css_old = """.hero-content { position: relative; z-index: 2; max-width: 720px; }"""
hero_css_new = """.hero-content { position: relative; z-index: 2; width: 100%; }"""

sub_css_old = """.hero-sub {
  color: #E4EAE0;
  font-size: 1.15rem;
  max-width: 560px;
  margin-bottom: var(--space-lg);
}"""
sub_css_new = """.hero-sub {
  color: #E4EAE0;
  font-size: 1.15rem;
  max-width: 100%;
  margin-bottom: var(--space-lg);
}"""

with open("css/style.css", "r") as f:
    css = f.read()

if hero_css_old in css:
    css = css.replace(hero_css_old, hero_css_new)
    print("✅ .hero-content widened to full container width")
else:
    print("⚠️  .hero-content rule not found as expected — check manually")

if sub_css_old in css:
    css = css.replace(sub_css_old, sub_css_new)
    print("✅ .hero-sub widened to full width")
else:
    print("⚠️  .hero-sub rule not found as expected — check manually")

with open("css/style.css", "w") as f:
    f.write(css)

print("---")
print("Hotfix complete.")
