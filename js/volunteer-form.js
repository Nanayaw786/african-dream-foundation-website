// ============================================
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
