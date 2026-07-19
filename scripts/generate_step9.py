import os

# ---------- get-involved.html ----------
get_involved_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Get Involved | The African Dream Foundation</title>
<meta name="description" content="Volunteer with The African Dream Foundation. Join our education, health, youth empowerment, and community development programs across Ghana.">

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
    <p class="eyebrow" style="color: var(--color-gold);">Get Involved</p>
    <h1 style="color: var(--color-white);">Your Time Is As Valuable As Your Money.</h1>
  </div>
</section>

<!-- ============ WAYS TO VOLUNTEER ============ -->
<section class="section">
  <div class="container">
    <div class="section-intro">
      <p class="eyebrow">Ways To Help</p>
      <h2>Find Where You Fit</h2>
    </div>
    <div class="grid grid-4">
      <div class="card involve-card">
        <h3>Field Volunteer</h3>
        <p>Join outreach trips for education, health, or community development programs across Ghana.</p>
      </div>
      <div class="card involve-card">
        <h3>Skilled Volunteer</h3>
        <p>Offer expertise in teaching, healthcare, design, marketing, or finance on a project basis.</p>
      </div>
      <div class="card involve-card">
        <h3>Corporate Partner</h3>
        <p>Sponsor a program, run a workplace giving campaign, or provide in-kind resources.</p>
      </div>
      <div class="card involve-card">
        <h3>Remote Support</h3>
        <p>Help from anywhere with content, translation, fundraising, or admin support.</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ VOLUNTEER FORM ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="volunteer-form-layout">
      <div class="volunteer-intro">
        <p class="eyebrow">Volunteer Application</p>
        <h2>Tell Us About Yourself</h2>
        <p>Fill out the form and our team will reach out within 5 business days to discuss next steps.</p>
      </div>

      <form
        id="volunteerForm"
        class="volunteer-form card"
        action="https://formspree.io/f/YOUR_FORM_ID"
        method="POST"
      >
        <div class="form-group">
          <label for="volName">Full Name</label>
          <input type="text" id="volName" name="name" required placeholder="Your name">
        </div>

        <div class="form-group">
          <label for="volEmail">Email Address</label>
          <input type="email" id="volEmail" name="email" required placeholder="you@example.com">
        </div>

        <div class="form-group">
          <label for="volPhone">Phone Number</label>
          <input type="tel" id="volPhone" name="phone" placeholder="+233 ...">
        </div>

        <div class="form-group">
          <label for="volLocation">City / Region</label>
          <input type="text" id="volLocation" name="location" placeholder="e.g. Accra, Kumasi, Tamale">
        </div>

        <div class="form-group">
          <label for="volInterest">Area of Interest</label>
          <select id="volInterest" name="interest" required>
            <option value="" disabled selected>Select an area</option>
            <option value="Field Volunteer">Field Volunteer</option>
            <option value="Skilled Volunteer">Skilled Volunteer</option>
            <option value="Corporate Partner">Corporate Partner</option>
            <option value="Remote Support">Remote Support</option>
          </select>
        </div>

        <div class="form-group">
          <label for="volSkills">Relevant Skills / Experience</label>
          <textarea id="volSkills" name="skills" placeholder="Tell us what you'd bring to the team"></textarea>
        </div>

        <div class="form-group">
          <label for="volAvailability">Availability</label>
          <input type="text" id="volAvailability" name="availability" placeholder="e.g. Weekends, 5 hrs/week">
        </div>

        <button type="submit" class="btn btn-primary" style="width: 100%;">Submit Application</button>
        <p id="volunteerFormStatus" class="form-status"></p>
      </form>
    </div>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script src="js/volunteer-form.js"></script>
<script>
  renderHeader('get-involved');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- js/volunteer-form.js ----------
volunteer_form_js = """// ============================================
// VOLUNTEER-FORM.JS — Formspree AJAX submission
// ============================================
// NOTE: Replace YOUR_FORM_ID in get-involved.html's form action
// with your real Formspree endpoint before going live.
// Get one at https://formspree.io -> New Form.

document.addEventListener('DOMContentLoaded', function() {
  const form = document.getElementById('volunteerForm');
  const status = document.getElementById('volunteerFormStatus');

  if (!form) return;

  form.addEventListener('submit', function(e) {
    e.preventDefault();

    if (form.action.indexOf('YOUR_FORM_ID') !== -1) {
      status.textContent = 'Form endpoint not connected yet. Add your Formspree form ID in get-involved.html.';
      status.classList.add('form-status-error');
      return;
    }

    const data = new FormData(form);
    status.textContent = 'Submitting...';
    status.classList.remove('form-status-error', 'form-status-success');

    fetch(form.action, {
      method: 'POST',
      body: data,
      headers: { 'Accept': 'application/json' }
    })
    .then(function(response) {
      if (response.ok) {
        status.textContent = "Thank you! We've received your application and will be in touch soon.";
        status.classList.add('form-status-success');
        form.reset();
      } else {
        status.textContent = 'Something went wrong. Please try again or email us directly.';
        status.classList.add('form-status-error');
      }
    })
    .catch(function() {
      status.textContent = 'Network error. Please check your connection and try again.';
      status.classList.add('form-status-error');
    });
  });
});
"""

# ---------- get-involved-page-specific CSS (appended) ----------
get_involved_css = """

/* ============================================
   GET INVOLVED PAGE SPECIFIC STYLES
   ============================================ */

.involve-card { padding: var(--space-lg); text-align: left; }
.involve-card p { color: #5A5A54; font-size: 0.92rem; margin-top: 0.5rem; }

.volunteer-form-layout {
  display: grid;
  grid-template-columns: 1fr 1.4fr;
  gap: var(--space-xl);
  align-items: start;
}

.volunteer-intro p { color: #5A5A54; margin-top: var(--space-sm); }

.volunteer-form { padding: var(--space-lg); }

.form-status {
  margin-top: var(--space-sm);
  font-size: 0.9rem;
  text-align: center;
  min-height: 1.2em;
}
.form-status-success { color: var(--color-leaf); font-weight: 600; }
.form-status-error { color: #B0413E; font-weight: 600; }

@media (max-width: 900px) {
  .volunteer-form-layout { grid-template-columns: 1fr; }
}
"""

with open("get-involved.html", "w") as f:
    f.write(get_involved_html)

with open("js/volunteer-form.js", "w") as f:
    f.write(volunteer_form_js)

with open("css/style.css", "a") as f:
    f.write(get_involved_css)

print("✅ get-involved.html created")
print("✅ js/volunteer-form.js created (Formspree AJAX)")
print("✅ get-involved page styles appended to css/style.css")
