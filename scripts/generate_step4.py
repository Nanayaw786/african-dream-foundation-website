import os

# ---------- index.html ----------
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>The African Dream Foundation | Empowering Communities Across Ghana</title>
<meta name="description" content="The African Dream Foundation works across Ghana in education, health, youth empowerment, and community development. Donate or volunteer today.">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap" rel="stylesheet">

<link rel="stylesheet" href="css/style.css">
</head>
<body>

<div id="site-header"></div>

<!-- ============ HERO ============ -->
<section class="hero">
  <div class="hero-overlay"></div>
  <div class="container hero-content">
    <p class="eyebrow" style="color: var(--color-gold);">Ghana-Wide &middot; Since Day One</p>
    <h1 style="color: var(--color-white);">Every Dream Deserves<br>A Fighting Chance.</h1>
    <p class="hero-sub">
      We partner with communities across Ghana to expand access to education,
      healthcare, youth opportunity, and lasting development &mdash; one community at a time.
    </p>
    <div class="hero-actions">
      <a href="donate.html" class="btn btn-primary">Donate Now</a>
      <a href="get-involved.html" class="btn btn-secondary">Get Involved</a>
    </div>
  </div>
</section>

<!-- ============ TRUST STRIP ============ -->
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
      <h3 data-count="6">0</h3>
      <p>Years of Grassroots Work</p>
    </div>
    <div class="trust-item">
      <h3 data-count="90">0</h3>
      <p>% of Funds to Programs</p>
    </div>
  </div>
</section>

<!-- ============ MISSION SNAPSHOT ============ -->
<section class="section">
  <div class="container">
    <div class="mission-grid">
      <div class="mission-image">
        <div class="image-placeholder">Community Photo</div>
      </div>
      <div class="mission-text">
        <p class="eyebrow">Our Mission</p>
        <h2>Real Change, Built With Communities &mdash; Not For Them.</h2>
        <p>
          The African Dream Foundation exists to close the gap between where
          Ghanaian communities are and where they deserve to be. We work
          hand-in-hand with local leaders to design programs that last long
          after we leave &mdash; because sustainable change is never something
          you hand someone. It's something you build together.
        </p>
        <a href="about.html" class="btn btn-outline">Our Story</a>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROGRAM AREAS ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">Where We Work</p>
      <h2>Four Pillars of Lasting Change</h2>
      <p>Every program we run is built around one of four core focus areas.</p>
    </div>
    <div class="grid grid-4">
      <div class="card program-card">
        <div class="program-icon">01</div>
        <h3>Education</h3>
        <p>School support, scholarships, and literacy programs for children who deserve a real shot.</p>
      </div>
      <div class="card program-card">
        <div class="program-icon">02</div>
        <h3>Health &amp; Wellness</h3>
        <p>Community health outreach and maternal &amp; child health support in underserved areas.</p>
      </div>
      <div class="card program-card">
        <div class="program-icon">03</div>
        <h3>Youth Empowerment</h3>
        <p>Skills training, mentorship, and entrepreneurship support for Ghana's next generation.</p>
      </div>
      <div class="card program-card">
        <div class="program-icon">04</div>
        <h3>Community Development</h3>
        <p>Clean water access, infrastructure, and livelihood projects that outlast our involvement.</p>
      </div>
    </div>
    <div class="center-cta">
      <a href="programs.html" class="btn btn-outline">See All Programs</a>
    </div>
  </div>
</section>

<!-- ============ IMPACT TEASER ============ -->
<section class="section">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">Proof, Not Promises</p>
      <h2>Stories From the Communities We Serve</h2>
    </div>
    <div class="grid grid-3">
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Education</p>
          <h3>Ama's Story</h3>
          <p>A scholarship kept Ama in school through JHS &mdash; now she's headed to nursing training college.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Community Development</p>
          <h3>Clean Water in Kojokrom</h3>
          <p>A new borehole cut a 2-hour daily walk for water down to two minutes.</p>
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
    </div>
    <div class="center-cta">
      <a href="impact.html" class="btn btn-outline">Read More Stories</a>
    </div>
  </div>
</section>

<!-- ============ DONATE CTA BAND ============ -->
<section class="donate-band">
  <div class="container donate-band-inner">
    <h2>Your Gift Changes A Life Today.</h2>
    <p>100% of what you give is tracked. 90% goes directly to programs on the ground.</p>
    <a href="donate.html" class="btn btn-primary">Donate Now</a>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script>
  renderHeader('home');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- css/home.css (page-specific additions, appended to style.css) ----------
home_css = """

/* ============================================
   HOME PAGE SPECIFIC STYLES
   ============================================ */

.hero {
  position: relative;
  min-height: 88vh;
  display: flex;
  align-items: center;
  background: linear-gradient(180deg, rgba(31,61,43,0.55), rgba(31,61,43,0.75)),
              linear-gradient(135deg, var(--color-forest), var(--color-leaf));
  overflow: hidden;
}

.hero-content { position: relative; z-index: 2; max-width: 720px; }

.hero h1 { margin-bottom: var(--space-sm); }

.hero-sub {
  color: #E4EAE0;
  font-size: 1.15rem;
  max-width: 560px;
  margin-bottom: var(--space-lg);
}

.hero-actions { display: flex; gap: var(--space-sm); flex-wrap: wrap; }

.trust-strip {
  background: var(--color-forest);
  padding: var(--space-lg) 0;
}

.trust-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-md);
  text-align: center;
}

.trust-item h3 {
  color: var(--color-gold);
  font-size: 2.4rem;
  margin-bottom: 0.2rem;
}

.trust-item p {
  color: #C9D6CC;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.mission-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-xl);
  align-items: center;
}

.image-placeholder {
  background: var(--color-sage);
  border: 2px dashed var(--color-border);
  border-radius: var(--radius);
  aspect-ratio: 4/3;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #8A9A8E;
  font-size: 0.9rem;
}

.image-placeholder.small { aspect-ratio: 16/10; border-radius: var(--radius) var(--radius) 0 0; }

.mission-text p { margin: var(--space-sm) 0 var(--space-md); color: #5A5A54; }

.program-card { padding: var(--space-lg); text-align: left; }
.program-icon {
  font-family: var(--font-heading);
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-gold);
  margin-bottom: var(--space-sm);
}
.program-card p { color: #5A5A54; font-size: 0.92rem; margin-top: 0.5rem; }

.impact-card-body { padding: var(--space-md); }
.impact-card-body p:not(.eyebrow) { color: #5A5A54; font-size: 0.92rem; margin-top: 0.4rem; }

.center-cta { text-align: center; margin-top: var(--space-xl); }

.donate-band {
  background: linear-gradient(135deg, var(--color-forest), var(--color-leaf));
  padding: var(--space-2xl) 0;
  text-align: center;
}
.donate-band-inner h2 { color: var(--color-white); margin-bottom: var(--space-xs); }
.donate-band-inner p { color: #C9D6CC; margin-bottom: var(--space-lg); }

@media (max-width: 900px) {
  .trust-grid { grid-template-columns: repeat(2, 1fr); }
  .mission-grid { grid-template-columns: 1fr; }
}
"""

# ---------- js/main.js ----------
main_js = """// ============================================
// MAIN.JS — site-wide interactions
// ============================================

// Animated counter for trust strip stats
function animateCounters() {
  const counters = document.querySelectorAll('[data-count]');
  if (!counters.length) return;

  counters.forEach(function(counter) {
    const target = parseInt(counter.getAttribute('data-count'), 10);
    const duration = 1400;
    const startTime = performance.now();

    function update(currentTime) {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      counter.textContent = Math.floor(eased * target).toLocaleString();
      if (progress < 1) {
        requestAnimationFrame(update);
      } else {
        counter.textContent = target.toLocaleString();
      }
    }
    requestAnimationFrame(update);
  });
}

// Trigger counters when trust strip scrolls into view
function initScrollTriggers() {
  const trustStrip = document.querySelector('.trust-strip');
  if (!trustStrip) return;

  const observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (entry.isIntersecting) {
        animateCounters();
        observer.disconnect();
      }
    });
  }, { threshold: 0.4 });

  observer.observe(trustStrip);
}

document.addEventListener('DOMContentLoaded', function() {
  initScrollTriggers();
});
"""

with open("index.html", "w") as f:
    f.write(index_html)

# Append home-specific styles to style.css
with open("css/style.css", "a") as f:
    f.write(home_css)

with open("js/main.js", "w") as f:
    f.write(main_js)

print("✅ index.html created")
print("✅ home page styles appended to css/style.css")
print("✅ js/main.js created")
