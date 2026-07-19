import os

# ---------- donate.html ----------
donate_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Donate | The African Dream Foundation</title>
<meta name="description" content="Support education, health, youth empowerment, and community development across Ghana. Donate securely via Paystack.">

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
    <p class="eyebrow" style="color: var(--color-gold);">Donate</p>
    <h1 style="color: var(--color-white);">Your Gift Goes To Work Immediately.</h1>
  </div>
</section>

<!-- ============ DONATE SECTION ============ -->
<section class="section">
  <div class="container donate-layout">

    <!-- Form -->
    <div class="donate-form-wrap">
      <h2>Make A Donation</h2>
      <p class="donate-form-sub">Secure payment via card or Mobile Money, powered by Paystack.</p>

      <form id="donateForm" class="donate-form">

        <div class="form-group">
          <label>Select Amount (GHS)</label>
          <div class="amount-grid" id="amountGrid">
            <button type="button" class="amount-btn" data-amount="50">GHS 50</button>
            <button type="button" class="amount-btn" data-amount="100">GHS 100</button>
            <button type="button" class="amount-btn" data-amount="250">GHS 250</button>
            <button type="button" class="amount-btn" data-amount="500">GHS 500</button>
          </div>
          <input type="number" id="customAmount" placeholder="Or enter a custom amount" min="10" style="margin-top: 0.8rem;">
        </div>

        <div class="form-group">
          <label for="donorName">Full Name</label>
          <input type="text" id="donorName" required placeholder="Your name">
        </div>

        <div class="form-group">
          <label for="donorEmail">Email Address</label>
          <input type="email" id="donorEmail" required placeholder="you@example.com">
        </div>

        <div class="form-group">
          <label for="donationNote">Message (optional)</label>
          <textarea id="donationNote" placeholder="Dedicate this gift or leave a note"></textarea>
        </div>

        <button type="submit" class="btn btn-primary donate-submit" id="donateSubmitBtn">
          Donate Now
        </button>

        <p class="donate-security-note">🔒 Payments are processed securely by Paystack. We never store your card details.</p>
      </form>
    </div>

    <!-- Sidebar -->
    <aside class="donate-sidebar">
      <div class="card donate-info-card">
        <h3>Where Your Money Goes</h3>
        <ul class="allocation-list">
          <li><span>Programs</span><strong>90%</strong></li>
          <li><span>Operations</span><strong>7%</strong></li>
          <li><span>Admin</span><strong>3%</strong></li>
        </ul>
      </div>
      <div class="card donate-info-card">
        <h3>What GHS 100 Can Do</h3>
        <p>Covers a month of school supplies for one child, or contributes toward a household's clean water access.</p>
      </div>
      <div class="card donate-info-card">
        <h3>Other Ways To Give</h3>
        <p>Interested in corporate partnerships or in-kind donations? <a href="contact.html" style="color: var(--color-leaf); font-weight: 600;">Contact us</a>.</p>
      </div>
    </aside>

  </div>
</section>

<div id="site-footer"></div>

<script src="js/components.js"></script>
<script src="js/main.js"></script>
<script src="https://js.paystack.co/v1/inline.js"></script>
<script src="js/donate.js"></script>
<script>
  renderHeader('donate');
  renderFooter();
</script>
</body>
</html>
"""

# ---------- js/donate.js ----------
donate_js = """// ============================================
// DONATE.JS — Paystack Inline Checkout
// ============================================

// TODO: Replace with your real Paystack PUBLIC key (Settings > API Keys & Webhooks)
// Use the pk_test_... key while testing, switch to pk_live_... when ready to go live.
const PAYSTACK_PUBLIC_KEY = "pk_test_REPLACE_WITH_YOUR_PUBLIC_KEY";

let selectedAmount = 100; // default GHS amount

document.addEventListener('DOMContentLoaded', function() {
  const amountButtons = document.querySelectorAll('.amount-btn');
  const customAmountInput = document.getElementById('customAmount');
  const form = document.getElementById('donateForm');

  // Preset amount selection
  amountButtons.forEach(function(btn) {
    btn.addEventListener('click', function() {
      amountButtons.forEach(function(b) { b.classList.remove('selected'); });
      btn.classList.add('selected');
      selectedAmount = parseInt(btn.getAttribute('data-amount'), 10);
      customAmountInput.value = '';
    });
  });

  // Default-select the first preset
  if (amountButtons.length) amountButtons[0].classList.add('selected');

  // Custom amount overrides preset selection
  customAmountInput.addEventListener('input', function() {
    if (customAmountInput.value) {
      amountButtons.forEach(function(b) { b.classList.remove('selected'); });
      selectedAmount = parseInt(customAmountInput.value, 10);
    }
  });

  form.addEventListener('submit', function(e) {
    e.preventDefault();

    const email = document.getElementById('donorEmail').value.trim();
    const name = document.getElementById('donorName').value.trim();

    if (!email || !name) {
      alert('Please fill in your name and email.');
      return;
    }

    if (!selectedAmount || selectedAmount < 10) {
      alert('Please select or enter a valid donation amount (minimum GHS 10).');
      return;
    }

    if (PAYSTACK_PUBLIC_KEY.indexOf('REPLACE') !== -1) {
      alert('Paystack public key not set yet. Add your key in js/donate.js before accepting live donations.');
      return;
    }

    launchPaystack(email, name, selectedAmount);
  });
});

function launchPaystack(email, name, amountGHS) {
  const handler = PaystackPop.setup({
    key: PAYSTACK_PUBLIC_KEY,
    email: email,
    amount: amountGHS * 100, // Paystack expects amount in kobo/pesewas (smallest currency unit)
    currency: 'GHS',
    metadata: {
      custom_fields: [
        { display_name: "Donor Name", variable_name: "donor_name", value: name }
      ]
    },
    callback: function(response) {
      // NOTE: For production, send response.reference to a server-side
      // endpoint to verify the transaction with Paystack's Verify Transaction API
      // before treating it as confirmed. This client-side callback alone
      // confirms the popup completed, not that funds are guaranteed settled.
      window.location.href = 'thank-you.html?ref=' + response.reference;
    },
    onClose: function() {
      console.log('Donation window closed without completing.');
    }
  });
  handler.openIframe();
}
"""

# ---------- donate-page-specific CSS (appended) ----------
donate_css = """

/* ============================================
   DONATE PAGE SPECIFIC STYLES
   ============================================ */

.donate-layout {
  display: grid;
  grid-template-columns: 1.6fr 1fr;
  gap: var(--space-xl);
  align-items: start;
}

.donate-form-wrap h2 { margin-bottom: 0.3rem; }
.donate-form-sub { color: #5A5A54; margin-bottom: var(--space-lg); }

.donate-form {
  background: var(--color-white);
  padding: var(--space-lg);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}

.amount-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0.6rem;
}

.amount-btn {
  padding: 0.8rem 0.5rem;
  border: 2px solid var(--color-border);
  border-radius: 8px;
  font-weight: 600;
  color: var(--color-forest);
  background: var(--color-white);
  transition: var(--transition);
}
.amount-btn:hover { border-color: var(--color-leaf); }
.amount-btn.selected {
  background: var(--color-forest);
  border-color: var(--color-forest);
  color: var(--color-white);
}

.donate-submit { width: 100%; margin-top: var(--space-sm); }

.donate-security-note {
  text-align: center;
  font-size: 0.82rem;
  color: #8A9A8E;
  margin-top: var(--space-sm);
}

.donate-sidebar { display: flex; flex-direction: column; gap: var(--space-md); }
.donate-info-card { padding: var(--space-md); }
.donate-info-card h3 { font-size: 1rem; margin-bottom: var(--space-xs); }
.donate-info-card p { font-size: 0.9rem; color: #5A5A54; }

.allocation-list li {
  display: flex;
  justify-content: space-between;
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--color-border);
  font-size: 0.9rem;
}
.allocation-list li:last-child { border-bottom: none; }
.allocation-list strong { color: var(--color-gold-dark); }

@media (max-width: 900px) {
  .donate-layout { grid-template-columns: 1fr; }
  .amount-grid { grid-template-columns: repeat(2, 1fr); }
}
"""

with open("donate.html", "w") as f:
    f.write(donate_html)

with open("js/donate.js", "w") as f:
    f.write(donate_js)

with open("css/style.css", "a") as f:
    f.write(donate_css)

print("✅ donate.html created")
print("✅ js/donate.js created (Paystack Inline integration)")
print("✅ donate page styles appended to css/style.css")
