import os

# ============================================
# 1. UPDATE index.html — motto in eyebrow, refined hero sub
# ============================================
with open("index.html", "r") as f:
    idx = f.read()

old_eyebrow = '<p class="eyebrow" style="color: var(--color-gold);">Ghana-Wide &middot; Since Day One</p>'
new_eyebrow = '<p class="eyebrow" style="color: var(--color-gold);">Inspiring Dreams, Transforming Lives.</p>'

old_sub = """<p class="hero-sub">
      We partner with communities across Ghana to expand access to education,
      healthcare, youth opportunity, and lasting development &mdash; one community at a time.
    </p>"""
new_sub = """<p class="hero-sub">
      We empower children and underserved communities by providing access to
      quality education, healthcare, and sustainable opportunities &mdash; unlocking
      their full potential and fostering a generation of confident, capable leaders.
    </p>"""

changed = 0
if old_eyebrow in idx:
    idx = idx.replace(old_eyebrow, new_eyebrow)
    changed += 1
if old_sub in idx:
    idx = idx.replace(old_sub, new_sub)
    changed += 1

with open("index.html", "w") as f:
    f.write(idx)

print("✅ index.html hero updated (" + str(changed) + "/2 blocks replaced)")

# ============================================
# 2. UPDATE about.html — official Mission/Vision + Motto banner + Core Values
# ============================================
with open("about.html", "r") as f:
    about = f.read()

old_mission = """<div class="card value-card">
        <h3>Our Mission</h3>
        <p>To close the gap between where Ghanaian communities are and where they deserve to be, through education, health, youth empowerment, and sustainable development.</p>
      </div>"""
new_mission = """<div class="card value-card">
        <h3>Our Mission</h3>
        <p>To empower children and underserved communities across Africa by providing access to quality education, healthcare, and sustainable opportunities&mdash;unlocking their full potential and fostering a generation of confident, capable leaders.</p>
      </div>"""

old_vision = """<div class="card value-card">
        <h3>Our Vision</h3>
        <p>A Ghana where every community has the resources, opportunity, and support to build its own future &mdash; without dependency on outside aid.</p>
      </div>"""
new_vision = """<div class="card value-card">
        <h3>Our Vision</h3>
        <p>To build a thriving Africa where every child has the opportunity to dream, grow, and succeed&mdash;free from limitations&mdash;and where empowered communities drive lasting social and economic transformation.</p>
      </div>"""

changed2 = 0
if old_mission in about:
    about = about.replace(old_mission, new_mission)
    changed2 += 1
if old_vision in about:
    about = about.replace(old_vision, new_vision)
    changed2 += 1

# Insert a motto banner right after the page-hero section
old_hero_close = """<h1 style="color: var(--color-white);">Started By a Community.<br>Still Led By Communities.</h1>
  </div>
</section>"""
new_hero_close = """<h1 style="color: var(--color-white);">Started By a Community.<br>Still Led By Communities.</h1>
  </div>
</section>

<!-- ============ MOTTO BANNER ============ -->
<section class="motto-banner">
  <div class="container">
    <p class="motto-text">&ldquo;Inspiring Dreams, Transforming Lives.&rdquo;</p>
    <p class="motto-sub">Empower. Educate. Elevate.</p>
  </div>
</section>"""

if old_hero_close in about:
    about = about.replace(old_hero_close, new_hero_close)
    changed2 += 1

# Insert Core Values section right before the Team section
core_values = [
    ("01", "Empowerment", "We believe in equipping individuals&mdash;especially children and youth&mdash;with the tools, knowledge, and confidence to shape their own future."),
    ("02", "Education", "We prioritize access to quality education as a foundation for growth, opportunity, and long-term success."),
    ("03", "Integrity", "We operate with honesty, transparency, and accountability in all our actions and partnerships."),
    ("04", "Compassion", "We serve with empathy, respect, and a deep commitment to improving the lives of those in need."),
    ("05", "Equity &amp; Inclusion", "We are dedicated to creating equal opportunities for all, regardless of background, gender, or circumstance."),
    ("06", "Sustainability", "We focus on long-term solutions that create lasting impact within communities across Africa."),
    ("07", "Collaboration", "We believe in the power of partnerships&mdash;working together with communities, organizations, and supporters to achieve greater impact."),
    ("08", "Innovation", "We embrace creative and forward-thinking solutions to address social challenges effectively."),
    ("09", "Leadership Development", "We nurture future leaders who will inspire change and drive progress within their communities."),
    ("10", "Cultural Pride", "We celebrate and promote African heritage, identity, and values as a source of strength and inspiration.")
]

values_cards_html = ""
for num, title, desc in core_values:
    values_cards_html += """
      <div class="card core-value-card">
        <div class="program-icon">""" + num + """</div>
        <h3>""" + title + """</h3>
        <p>""" + desc + """</p>
      </div>"""

core_values_section = """
<!-- ============ CORE VALUES ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">What Guides Us</p>
      <h2>Our Core Values</h2>
      <p>Ten principles that shape every program, partnership, and decision we make.</p>
    </div>
    <div class="grid grid-2 core-values-grid">""" + values_cards_html + """
    </div>
  </div>
</section>

"""

old_team_marker = """<!-- ============ TEAM ============ -->"""
new_team_marker = core_values_section + """<!-- ============ TEAM ============ -->"""

if old_team_marker in about:
    about = about.replace(old_team_marker, new_team_marker)
    changed2 += 1

with open("about.html", "w") as f:
    f.write(about)

print("✅ about.html updated (" + str(changed2) + "/4 blocks replaced/inserted)")

# ============================================
# 3. CSS for motto banner + core values grid (appended)
# ============================================
content_css = """

/* ============================================
   MOTTO BANNER + CORE VALUES STYLES
   ============================================ */

.motto-banner {
  background: var(--color-sage);
  padding: var(--space-lg) 0;
  text-align: center;
  border-bottom: 1px solid var(--color-border);
}

.motto-text {
  font-family: var(--font-heading);
  font-size: 1.4rem;
  font-style: italic;
  color: var(--color-forest);
  margin-bottom: 0.3rem;
}

.motto-sub {
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--color-gold-dark);
}

.core-values-grid { gap: var(--space-md); }

.core-value-card { padding: var(--space-lg); text-align: left; }
.core-value-card p { color: #5A5A54; font-size: 0.92rem; margin-top: 0.4rem; }

@media (max-width: 768px) {
  .motto-text { font-size: 1.15rem; }
}
"""

with open("css/style.css", "a") as f:
    f.write(content_css)

print("✅ motto banner + core values styles appended to css/style.css")
print("--- Content update complete ---")
