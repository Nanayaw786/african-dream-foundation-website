import os

# ---------- about.html ----------
about_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>About Us | The African Dream Foundation</title>
<meta name="description" content="Learn the story, mission, and team behind The African Dream Foundation — a Ghana-wide NGO working in education, health, youth empowerment, and community development.">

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
    <p class="eyebrow" style="color: var(--color-gold);">About Us</p>
    <h1 style="color: var(--color-white);">Started By a Community.<br>Still Led By Communities.</h1>
  </div>
</section>

<!-- ============ OUR STORY ============ -->
<section class="section">
  <div class="container">
    <div class="mission-grid">
      <div class="mission-text">
        <p class="eyebrow">Our Story</p>
        <h2>It Started With One Village Asking For A Well.</h2>
        <p>
          The African Dream Foundation began as a small group of volunteers responding
          to a single request from a rural community outside Kumasi: help us access clean water.
          What followed was six years of listening first and building second &mdash; expanding from
          one borehole project into a Ghana-wide organization working across education, health,
          youth empowerment, and community development.
        </p>
        <p>
          We're still guided by the same principle that started it all: communities know what
          they need. Our job is to listen, resource, and walk alongside them &mdash; not to arrive
          with a pre-built solution.
        </p>
      </div>
      <div class="mission-image">
        <div class="image-placeholder">Founding Story Photo</div>
      </div>
    </div>
  </div>
</section>

<!-- ============ MISSION / VISION / VALUES ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="grid grid-3">
      <div class="card value-card">
        <h3>Our Mission</h3>
        <p>To close the gap between where Ghanaian communities are and where they deserve to be, through education, health, youth empowerment, and sustainable development.</p>
      </div>
      <div class="card value-card">
        <h3>Our Vision</h3>
        <p>A Ghana where every community has the resources, opportunity, and support to build its own future &mdash; without dependency on outside aid.</p>
      </div>
      <div class="card value-card">
        <h3>Our Approach</h3>
        <p>Community-led design. Local partnership. Transparent reporting. We measure success by what outlasts our involvement, not by what we build.</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ TEAM ============ -->
<section class="section">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">Our Team</p>
      <h2>The People Behind The Work</h2>
      <p>A small, dedicated team based in Accra, working directly with community partners across the country.</p>
    </div>
    <div class="grid grid-4">
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Ama Owusu</h3>
        <p class="team-role">Executive Director</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Kwabena Mensah</h3>
        <p class="team-role">Programs Director</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Efua Asante</h3>
        <p class="team-role">Community Partnerships Lead</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Kofi Boateng</h3>
        <p class="team-role">Finance &amp; Operations</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ CTA BAND ============ -->
<section class="donate-band">
  <div class="container donate-band-inner">
    <h2>Want To Be Part Of The Story?</h2>
    <p>Whether you give, volunteer, or partner with us &mdash; there's a place for you here.</p>
    <div class="hero-actions" style="justify-content: center;">
      <a href="donate.html" class="btn btn-primary">Donate</a>
      <a href="get-involved.html" class="btn btn-secondary">Volunteer</a>
    </div>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script>
  renderHeader('about');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- about-page-specific CSS (appended) ----------
about_css = """

/* ============================================
   ABOUT PAGE SPECIFIC STYLES
   ============================================ */

.page-hero {
  background: linear-gradient(135deg, var(--color-forest), var(--color-leaf));
  padding: var(--space-2xl) 0 var(--space-xl);
}

.page-hero h1 { max-width: 640px; }

.value-card { padding: var(--space-lg); text-align: left; }
.value-card p { color: #5A5A54; margin-top: var(--space-sm); font-size: 0.95rem; }

.team-card { text-align: center; }
.team-photo { aspect-ratio: 1/1; border-radius: 50%; margin: 0 auto var(--space-sm); max-width: 160px; }
.team-card h3 { font-size: 1.05rem; margin-bottom: 0.2rem; }
.team-role { color: var(--color-gold-dark); font-size: 0.85rem; font-weight: 600; }
"""

with open("about.html", "w") as f:
    f.write(about_html)

with open("css/style.css", "a") as f:
    f.write(about_css)

print("✅ about.html created")
print("✅ about page styles appended to css/style.css")
