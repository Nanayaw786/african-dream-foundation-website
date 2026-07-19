import os

# ---------- impact.html ----------
impact_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Our Impact | The African Dream Foundation</title>
<meta name="description" content="Real stories, testimonials, and measurable results from The African Dream Foundation's work across Ghana.">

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
    <p class="eyebrow" style="color: var(--color-gold);">Our Impact</p>
    <h1 style="color: var(--color-white);">Numbers Matter.<br>So Do The People Behind Them.</h1>
  </div>
</section>

<!-- ============ METRICS BAND ============ -->
<section class="trust-strip">
  <div class="container trust-grid">
    <div class="trust-item">
      <h3 data-count="12000">0</h3>
      <p>Lives Directly Impacted</p>
    </div>
    <div class="trust-item">
      <h3 data-count="48">0</h3>
      <p>Communities Reached</p>
    </div>
    <div class="trust-item">
      <h3 data-count="1200">0</h3>
      <p>Students Supported</p>
    </div>
    <div class="trust-item">
      <h3 data-count="30">0</h3>
      <p>Clean Water Projects</p>
    </div>
  </div>
</section>

<!-- ============ FEATURED STORY ============ -->
<section class="section">
  <div class="container">
    <div class="mission-grid">
      <div class="mission-image">
        <div class="image-placeholder">Ama's Photo</div>
      </div>
      <div class="mission-text">
        <p class="eyebrow">Featured Story &mdash; Education</p>
        <h2>Ama's Story: From Dropout Risk to Nursing College</h2>
        <p>
          At 14, Ama was weeks from leaving school &mdash; her family couldn't
          cover fees after a difficult harvest season. A scholarship through
          our Education program kept her enrolled through JHS and SHS.
          Today, she's in her first year of nursing training college in
          Kumasi, and mentors two younger scholarship recipients in her
          hometown.
        </p>
        <p class="story-quote">"I used to think my education ended with my father's harvest. Now I'm going to be the one taking care of my community's health."</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ CASE STUDIES GRID ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">More Stories</p>
      <h2>Impact Across Every Program</h2>
    </div>
    <div class="grid grid-3">
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Community Development</p>
          <h3>Clean Water in Kojokrom</h3>
          <p>A new borehole cut a 2-hour daily walk for water down to two minutes for 400+ residents.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Youth Empowerment</p>
          <h3>Kwame's Workshop</h3>
          <p>A small business grant turned a carpentry apprenticeship into a thriving workshop employing five people.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Health &amp; Wellness</p>
          <h3>Mobile Clinic Reaches Nkwanta</h3>
          <p>Our first mobile health outreach screened over 300 residents and referred 40 for follow-up care.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ TESTIMONIALS ============ -->
<section class="section">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">In Their Words</p>
      <h2>What Communities &amp; Partners Say</h2>
    </div>
    <div class="grid grid-3">
      <div class="card testimonial-card">
        <p class="testimonial-text">"They didn't just build the well and leave. They trained us to maintain it ourselves. That's the difference."</p>
        <p class="testimonial-author">&mdash; Community Elder, Kojokrom</p>
      </div>
      <div class="card testimonial-card">
        <p class="testimonial-text">"My daughter is the first in our family to finish senior high school. That scholarship changed our family's story."</p>
        <p class="testimonial-author">&mdash; Parent, Scholarship Program</p>
      </div>
      <div class="card testimonial-card">
        <p class="testimonial-text">"As a partner organization, their transparency around fund use is what made us comfortable co-funding projects."</p>
        <p class="testimonial-author">&mdash; Partner Organization</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ CTA BAND ============ -->
<section class="donate-band">
  <div class="container donate-band-inner">
    <h2>Be Part Of The Next Story.</h2>
    <p>Every gift and every volunteer hour writes the next chapter.</p>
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
  renderHeader('impact');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- impact-page-specific CSS (appended) ----------
impact_css = """

/* ============================================
   IMPACT PAGE SPECIFIC STYLES
   ============================================ */

.story-quote {
  margin-top: var(--space-md);
  padding-left: var(--space-md);
  border-left: 3px solid var(--color-gold);
  font-family: var(--font-heading);
  font-style: italic;
  font-size: 1.1rem;
  color: var(--color-forest);
}

.testimonial-card { padding: var(--space-lg); text-align: left; }
.testimonial-text {
  font-family: var(--font-heading);
  font-style: italic;
  color: var(--color-charcoal);
  margin-bottom: var(--space-md);
  font-size: 1.02rem;
  line-height: 1.6;
}
.testimonial-author {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--color-gold-dark);
}
"""

with open("impact.html", "w") as f:
    f.write(impact_html)

with open("css/style.css", "a") as f:
    f.write(impact_css)

print("✅ impact.html created")
print("✅ impact page styles appended to css/style.css")
