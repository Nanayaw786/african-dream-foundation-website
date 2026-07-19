import os

mobile_css = """

/* ============================================
   COMPREHENSIVE MOBILE RESPONSIVENESS PASS
   ============================================ */

/* Prevent any horizontal scroll from oversized elements */
html, body {
  overflow-x: hidden;
  width: 100%;
}

* { max-width: 100%; }

/* ---------- iOS Safari: prevent auto-zoom on form focus ---------- */
/* iOS zooms in automatically if input font-size is below 16px */
@media (max-width: 768px) {
  .form-group input,
  .form-group select,
  .form-group textarea {
    font-size: 16px;
  }
}

/* ---------- Touch target sizing (WCAG: min 44x44px) ---------- */
@media (max-width: 768px) {
  .nav-toggle {
    padding: 10px;
    margin: -10px;
  }

  .btn {
    min-height: 46px;
    padding: 0.85rem 1.6rem;
  }

  .amount-btn {
    min-height: 46px;
  }

  .nav-links a {
    padding: 0.9rem 0;
    display: block;
    width: 100%;
  }

  .social-links a {
    min-width: 40px;
    min-height: 40px;
  }
}

/* ---------- Tablet breakpoint refinements (900px already covers grid stacking) ---------- */
@media (max-width: 900px) {
  .container { padding: 0 var(--space-sm); }
}

/* ---------- Mid-size phones (600px) ---------- */
@media (max-width: 600px) {
  :root {
    --space-xl: 2.5rem;
    --space-2xl: 3.5rem;
  }

  .nav-wrap { padding: var(--space-xs) var(--space-sm); }
  .logo { font-size: 1.1rem; }

  .hero { min-height: auto; padding: var(--space-2xl) 0; }
  .hero-actions { flex-direction: column; width: 100%; }
  .hero-actions .btn { width: 100%; }

  .donate-band-inner .hero-actions { flex-direction: row; flex-wrap: wrap; }
  .donate-band-inner .hero-actions .btn { width: auto; }

  .page-hero { padding: var(--space-xl) 0 var(--space-lg); }

  .trust-item h3 { font-size: 1.9rem; }

  .footer-grid { gap: var(--space-md); }
  .footer-bottom { text-align: left; }

  .amount-grid { grid-template-columns: repeat(2, 1fr); }

  .core-value-card, .program-card, .involve-card, .value-card {
    padding: var(--space-md);
  }
}

/* ---------- Small phones (420px and under) ---------- */
@media (max-width: 420px) {
  h1 { font-size: 1.9rem; }
  h2 { font-size: 1.5rem; }

  .btn { font-size: 0.88rem; padding: 0.8rem 1.3rem; }

  .amount-grid { grid-template-columns: repeat(2, 1fr); gap: 0.5rem; }
  .amount-btn { font-size: 0.85rem; padding: 0.7rem 0.4rem; }

  .team-photo { max-width: 120px; }

  .donate-form, .contact-form, .volunteer-form {
    padding: var(--space-md);
  }
}

/* ---------- Consistent image-before-text order on mobile for program-detail ---------- */
/* Ensures programs always show image first on mobile, regardless of desktop reverse layout */
@media (max-width: 900px) {
  .program-detail-image { order: 1 !important; }
  .program-detail-text { order: 2 !important; }
}

/* ---------- Fix image-placeholder from stretching too tall on narrow screens ---------- */
@media (max-width: 600px) {
  .image-placeholder { aspect-ratio: 16/10; }
  .map-placeholder { height: 220px; }
}

/* ---------- Sticky header safe-area for notched devices ---------- */
.site-header {
  padding-top: env(safe-area-inset-top, 0);
}

/* ---------- Prevent long words/URLs from breaking layout ---------- */
p, h1, h2, h3, h4, a {
  overflow-wrap: break-word;
  word-wrap: break-word;
}

/* ---------- Table-like allocation list wraps cleanly ---------- */
@media (max-width: 480px) {
  .allocation-list li { font-size: 0.85rem; }
}
"""

with open("css/style.css", "a") as f:
    f.write(mobile_css)

print("✅ Comprehensive mobile responsiveness CSS appended to css/style.css")
print("--- Mobile pass complete ---")
