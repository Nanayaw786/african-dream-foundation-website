// ============================================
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
