import os

pages = ["index.html", "about.html", "programs.html", "impact.html",
         "donate.html", "get-involved.html", "contact.html",
         "404.html", "thank-you.html"]

# ---------- RE-CHECK: strip stray literal backslash-n sequences ----------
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
        print("↷ " + page + " already clean (no stray \\\\n found)")

print("--- " + str(fixed_count) + " pages fixed this run ---")

# ---------- FIX: remove forced <br> in homepage H1, let it flow naturally ----------
if os.path.exists("index.html"):
    with open("index.html", "r") as f:
        content = f.read()

    old_h1 = "<h1 style=\"color: var(--color-white);\">Every Dream Deserves<br>A Fighting Chance.</h1>"
    new_h1 = "<h1 style=\"color: var(--color-white);\">Every Dream Deserves A Fighting Chance.</h1>"

    if old_h1 in content:
        content = content.replace(old_h1, new_h1)
        with open("index.html", "w") as f:
            f.write(content)
        print("✅ Removed forced line-break from homepage H1")
    else:
        print("⚠️  H1 pattern not found exactly — may already be fixed, check manually")

# ---------- FIX: center hero text + buttons ----------
with open("css/style.css", "r") as f:
    css = f.read()

old_hero_content = """.hero-content { position: relative; z-index: 2; width: 100%; }"""
new_hero_content = """.hero-content { position: relative; z-index: 2; width: 100%; text-align: center; margin: 0 auto; }"""

old_hero_sub = """.hero-sub {
  color: #E4EAE0;
  font-size: 1.15rem;
  max-width: 100%;
  margin-bottom: var(--space-lg);
}"""
new_hero_sub = """.hero-sub {
  color: #E4EAE0;
  font-size: 1.15rem;
  max-width: 640px;
  margin: 0 auto var(--space-lg);
}"""

old_hero_actions = """.hero-actions { display: flex; gap: var(--space-sm); flex-wrap: wrap; }"""
new_hero_actions = """.hero-actions { display: flex; gap: var(--space-sm); flex-wrap: wrap; justify-content: center; }"""

old_hero_h1 = """.hero h1 { margin-bottom: var(--space-sm); }"""
new_hero_h1 = """.hero h1 { margin-bottom: var(--space-sm); white-space: normal; }"""

changed = 0
if old_hero_content in css:
    css = css.replace(old_hero_content, new_hero_content)
    changed += 1
if old_hero_sub in css:
    css = css.replace(old_hero_sub, new_hero_sub)
    changed += 1
if old_hero_actions in css:
    css = css.replace(old_hero_actions, new_hero_actions)
    changed += 1
if old_hero_h1 in css:
    css = css.replace(old_hero_h1, new_hero_h1)
    changed += 1

with open("css/style.css", "w") as f:
    f.write(css)

print("✅ Hero section centered (" + str(changed) + "/4 CSS rules updated)")
print("--- Hotfix complete ---")
