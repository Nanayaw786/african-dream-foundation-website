import os

# ---------- programs.html ----------
programs_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Our Programs | The African Dream Foundation</title>
<meta name="description" content="Explore our program areas: Education, Health & Wellness, Youth Empowerment, and Community Development across Ghana.">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap" rel="stylesheet">

<link rel="stylesheet" href="css/style.css">
</head>
<body>

<div id="site-header"></div>

<!-- ============ PAGE HERO ============ -->
<section class="page-hero">
  <div class="container">
    <p class="eyebrow" style="color: var(--color-gold);">Our Programs</p>
    <h1 style="color: var(--color-white);">Four Focus Areas.<br>One Goal &mdash; Lasting Change.</h1>
  </div>
</section>

<!-- ============ PROGRAM 1: EDUCATION ============ -->
<section class="section">
  <div class="container">
    <div class="program-detail">
      <div class="program-detail-image">
        <div class="image-placeholder">Education Program Photo</div>
      </div>
      <div class="program-detail-text">
        <p class="eyebrow">Program 01</p>
        <h2>Education</h2>
        <p>
          We support access to quality education through scholarships, school
          infrastructure improvements, and literacy programs in underserved
          communities. Our goal is simple: no child should miss school because
          of cost, distance, or lack of materials.
        </p>
        <ul class="program-list">
          <li>Scholarship funding for JHS &amp; SHS students</li>
          <li>School supply &amp; uniform distribution</li>
          <li>Community literacy &amp; after-school programs</li>
          <li>Teacher training partnerships</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROGRAM 2: HEALTH ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="program-detail reverse">
      <div class="program-detail-text">
        <p class="eyebrow">Program 02</p>
        <h2>Health &amp; Wellness</h2>
        <p>
          We run community health outreach and maternal &amp; child health
          initiatives that bring basic care closer to the people who need it
          most &mdash; especially in areas with limited access to clinics.
        </p>
        <ul class="program-list">
          <li>Mobile health outreach clinics</li>
          <li>Maternal &amp; child health education</li>
          <li>Malaria prevention &amp; supply distribution</li>
          <li>Community health worker training</li>
        </ul>
      </div>
      <div class="program-detail-image">
        <div class="image-placeholder">Health Program Photo</div>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROGRAM 3: YOUTH ============ -->
<section class="section">
  <div class="container">
    <div class="program-detail">
      <div class="program-detail-image">
        <div class="image-placeholder">Youth Empowerment Photo</div>
      </div>
      <div class="program-detail-text">
        <p class="eyebrow">Program 03</p>
        <h2>Youth Empowerment</h2>
        <p>
          We equip young people with practical skills, mentorship, and startup
          support to build sustainable livelihoods &mdash; turning potential
          into real economic opportunity.
        </p>
        <ul class="program-list">
          <li>Vocational &amp; trade skills training</li>
          <li>Small business &amp; entrepreneurship grants</li>
          <li>One-on-one mentorship programs</li>
          <li>Digital literacy workshops</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROGRAM 4: COMMUNITY DEV ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="program-detail reverse">
      <div class="program-detail-text">
        <p class="eyebrow">Program 04</p>
        <h2>Community Development</h2>
        <p>
          We partner with communities on infrastructure and livelihood
          projects that address root-level needs &mdash; clean water,
          sanitation, and income-generating resources built to last.
        </p>
        <ul class="program-list">
          <li>Borehole &amp; clean water access projects</li>
          <li>Sanitation infrastructure</li>
          <li>Agricultural &amp; livelihood support</li>
          <li>Community-led project planning</li>
        </ul>
      </div>
      <div class="program-detail-image">
        <div class="image-placeholder">Community Development Photo</div>
      </div>
    </div>
  </div>
</section>

<!-- ============ CTA BAND ============ -->
<section class="donate-band">
  <div class="container donate-band-inner">
    <h2>These Programs Run On Support Like Yours.</h2>
    <p>Every donation and every volunteer hour goes directly toward the work above.</p>
    <div class="hero-actions" style="justify-content: center;">
      <a href="donate.html" class="btn btn-primary">Donate</a>
      <a href="impact.html" class="btn btn-secondary">See Our Impact</a>
    </div>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script>
  renderHeader('programs');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- programs-page-specific CSS (appended) ----------
programs_css = """

/* ============================================
   PROGRAMS PAGE SPECIFIC STYLES
   ============================================ */

.program-detail {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-xl);
  align-items: center;
}

.program-detail.reverse .program-detail-image { order: 2; }
.program-detail.reverse .program-detail-text { order: 1; }

.program-detail-text p:not(.eyebrow) { color: #5A5A54; margin: var(--space-sm) 0 var(--space-md); }

.program-list li {
  position: relative;
  padding-left: 1.6rem;
  margin-bottom: 0.6rem;
  color: var(--color-charcoal);
  font-size: 0.95rem;
}
.program-list li::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0.5rem;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--color-gold);
}

@media (max-width: 900px) {
  .program-detail,
  .program-detail.reverse {
    grid-template-columns: 1fr;
  }
  .program-detail.reverse .program-detail-image,
  .program-detail.reverse .program-detail-text {
    order: initial;
  }
}
"""

with open("programs.html", "w") as f:
    f.write(programs_html)

with open("css/style.css", "a") as f:
    f.write(programs_css)

print("✅ programs.html created")
print("✅ programs page styles appended to css/style.css")
