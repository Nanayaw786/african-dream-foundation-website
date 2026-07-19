import os

# ---------- contact.html ----------
contact_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Contact Us | The African Dream Foundation</title>
<meta name="description" content="Get in touch with The African Dream Foundation. Reach out about partnerships, donations, volunteering, or general inquiries.">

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
    <p class="eyebrow" style="color: var(--color-gold);">Contact</p>
    <h1 style="color: var(--color-white);">We'd Love To Hear From You.</h1>
  </div>
</section>

<!-- ============ CONTACT LAYOUT ============ -->
<section class="section">
  <div class="container">
    <div class="contact-layout">

      <!-- Contact Info -->
      <div class="contact-info">
        <p class="eyebrow">Reach Us Directly</p>
        <h2>Get In Touch</h2>
        <p class="contact-info-sub">Whether you're a donor, volunteer, media contact, or potential partner &mdash; we want to hear from you.</p>

        <div class="contact-detail">
          <h4>Office</h4>
          <p>Accra, Ghana</p>
        </div>
        <div class="contact-detail">
          <h4>Email</h4>
          <p>info@africandreamfoundation.org</p>
        </div>
        <div class="contact-detail">
          <h4>Phone</h4>
          <p>+233 XX XXX XXXX</p>
        </div>
        <div class="contact-detail">
          <h4>Office Hours</h4>
          <p>Monday &ndash; Friday, 9:00 AM &ndash; 5:00 PM GMT</p>
        </div>

        <div class="social-links contact-socials">
          <a href="#" aria-label="Facebook">f</a>
          <a href="#" aria-label="Instagram">ig</a>
          <a href="#" aria-label="X">x</a>
        </div>
      </div>

      <!-- Contact Form -->
      <form
        id="contactForm"
        class="card contact-form"
        action="https://formspree.io/f/YOUR_FORM_ID"
        method="POST"
      >
        <div class="form-group">
          <label for="contactName">Full Name</label>
          <input type="text" id="contactName" name="name" required placeholder="Your name">
        </div>

        <div class="form-group">
          <label for="contactEmail">Email Address</label>
          <input type="email" id="contactEmail" name="email" required placeholder="you@example.com">
        </div>

        <div class="form-group">
          <label for="contactSubject">Subject</label>
          <select id="contactSubject" name="subject" required>
            <option value="" disabled selected>Select a topic</option>
            <option value="General Inquiry">General Inquiry</option>
            <option value="Donation Question">Donation Question</option>
            <option value="Volunteer Question">Volunteer Question</option>
            <option value="Partnership / Corporate">Partnership / Corporate</option>
            <option value="Media / Press">Media / Press</option>
          </select>
        </div>

        <div class="form-group">
          <label for="contactMessage">Message</label>
          <textarea id="contactMessage" name="message" required placeholder="How can we help?"></textarea>
        </div>

        <button type="submit" class="btn btn-primary" style="width: 100%;">Send Message</button>
        <p id="contactFormStatus" class="form-status"></p>
      </form>

    </div>
  </div>
</section>

<!-- ============ MAP PLACEHOLDER ============ -->
<section class="section section-alt">
  <div class="container">
    <div class="map-placeholder">Map Embed &mdash; Accra, Ghana</div>
  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script src="js/contact-form.js"></script>
<script>
  renderHeader('contact');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- js/contact-form.js ----------
contact_form_js = """// ============================================
// CONTACT-FORM.JS — Formspree AJAX submission
// ============================================
// NOTE: Replace YOUR_FORM_ID in contact.html's form action
// with your real Formspree endpoint before going live.
// You can use the SAME or a DIFFERENT Formspree form than
// the volunteer form -- separate forms make it easier to
// filter/tag submissions by type in your Formspree dashboard.

document.addEventListener('DOMContentLoaded', function() {
  const form = document.getElementById('contactForm');
  const status = document.getElementById('contactFormStatus');

  if (!form) return;

  form.addEventListener('submit', function(e) {
    e.preventDefault();

    if (form.action.indexOf('YOUR_FORM_ID') !== -1) {
      status.textContent = 'Form endpoint not connected yet. Add your Formspree form ID in contact.html.';
      status.classList.add('form-status-error');
      return;
    }

    const data = new FormData(form);
    status.textContent = 'Sending...';
    status.classList.remove('form-status-error', 'form-status-success');

    fetch(form.action, {
      method: 'POST',
      body: data,
      headers: { 'Accept': 'application/json' }
    })
    .then(function(response) {
      if (response.ok) {
        status.textContent = "Message sent! We'll respond within 2 business days.";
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

# ---------- contact-page-specific CSS (appended) ----------
contact_css = """

/* ============================================
   CONTACT PAGE SPECIFIC STYLES
   ============================================ */

.contact-layout {
  display: grid;
  grid-template-columns: 1fr 1.3fr;
  gap: var(--space-xl);
  align-items: start;
}

.contact-info-sub { color: #5A5A54; margin: var(--space-sm) 0 var(--space-lg); }

.contact-detail { margin-bottom: var(--space-md); }
.contact-detail h4 {
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--color-gold-dark);
  margin-bottom: 0.2rem;
}
.contact-detail p { color: var(--color-charcoal); font-weight: 500; }

.contact-socials { margin-top: var(--space-lg); }
.contact-socials a { background: var(--color-sage); color: var(--color-forest) !important; }
.contact-socials a:hover { background: var(--color-gold); color: var(--color-forest) !important; }

.contact-form { padding: var(--space-lg); }

.map-placeholder {
  background: var(--color-white);
  border: 2px dashed var(--color-border);
  border-radius: var(--radius);
  height: 320px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #8A9A8E;
}

@media (max-width: 900px) {
  .contact-layout { grid-template-columns: 1fr; }
}
"""

with open("contact.html", "w") as f:
    f.write(contact_html)

with open("js/contact-form.js", "w") as f:
    f.write(contact_form_js)

with open("css/style.css", "a") as f:
    f.write(contact_css)

print("✅ contact.html created")
print("✅ js/contact-form.js created (Formspree AJAX)")
print("✅ contact page styles appended to css/style.css")
