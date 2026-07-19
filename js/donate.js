// ============================================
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
