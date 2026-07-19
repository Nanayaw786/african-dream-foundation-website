import os

# ---------- css/style.css ----------
css_content = """/* ============================================
   THE AFRICAN DREAM FOUNDATION — DESIGN SYSTEM
   ============================================ */

:root {
  /* Colors */
  --color-forest: #1F3D2B;
  --color-leaf: #4A7856;
  --color-sage: #EDF3EC;
  --color-gold: #C99A3C;
  --color-gold-dark: #A87F2C;
  --color-cream: #FAF8F3;
  --color-charcoal: #2B2B28;
  --color-white: #FFFFFF;
  --color-border: #E0DDD3;

  /* Typography */
  --font-heading: 'Lora', Georgia, serif;
  --font-body: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;

  /* Spacing scale */
  --space-xs: 0.5rem;
  --space-sm: 1rem;
  --space-md: 1.5rem;
  --space-lg: 2.5rem;
  --space-xl: 4rem;
  --space-2xl: 6rem;

  /* Layout */
  --max-width: 1200px;
  --radius: 10px;
  --shadow: 0 4px 20px rgba(31, 61, 43, 0.08);
  --shadow-hover: 0 8px 30px rgba(31, 61, 43, 0.14);
  --transition: all 0.25s ease;
}

/* ---------- Reset ---------- */
* { margin: 0; padding: 0; box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  font-family: var(--font-body);
  color: var(--color-charcoal);
  background: var(--color-cream);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

img { max-width: 100%; display: block; }

a { text-decoration: none; color: inherit; }

ul { list-style: none; }

button { font-family: inherit; cursor: pointer; border: none; background: none; }

/* ---------- Typography ---------- */
h1, h2, h3, h4 {
  font-family: var(--font-heading);
  color: var(--color-forest);
  line-height: 1.25;
  font-weight: 600;
}

h1 { font-size: clamp(2.2rem, 5vw, 3.4rem); }
h2 { font-size: clamp(1.8rem, 4vw, 2.5rem); }
h3 { font-size: clamp(1.3rem, 3vw, 1.6rem); }

p { color: var(--color-charcoal); }

.eyebrow {
  display: inline-block;
  font-family: var(--font-body);
  font-size: 0.85rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--color-gold-dark);
  margin-bottom: var(--space-xs);
}

.section-intro {
  max-width: 640px;
  margin: 0 auto var(--space-xl);
  text-align: center;
}

.section-intro p { color: #5A5A54; margin-top: var(--space-sm); }

/* ---------- Layout helpers ---------- */
.container {
  max-width: var(--max-width);
  margin: 0 auto;
  padding: 0 var(--space-md);
}

.section { padding: var(--space-2xl) 0; }
.section-alt { background: var(--color-sage); }

.grid {
  display: grid;
  gap: var(--space-lg);
}

.grid-2 { grid-template-columns: repeat(2, 1fr); }
.grid-3 { grid-template-columns: repeat(3, 1fr); }
.grid-4 { grid-template-columns: repeat(4, 1fr); }

/* ---------- Buttons ---------- */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.9rem 1.8rem;
  border-radius: 50px;
  font-weight: 600;
  font-size: 0.95rem;
  transition: var(--transition);
  white-space: nowrap;
}

.btn-primary {
  background: var(--color-gold);
  color: var(--color-forest);
}
.btn-primary:hover {
  background: var(--color-gold-dark);
  transform: translateY(-2px);
  box-shadow: var(--shadow-hover);
}

.btn-secondary {
  background: transparent;
  color: var(--color-white);
  border: 2px solid var(--color-white);
}
.btn-secondary:hover {
  background: var(--color-white);
  color: var(--color-forest);
}

.btn-outline {
  background: transparent;
  color: var(--color-forest);
  border: 2px solid var(--color-forest);
}
.btn-outline:hover {
  background: var(--color-forest);
  color: var(--color-white);
}

/* ---------- Header / Nav ---------- */
.site-header {
  position: sticky;
  top: 0;
  z-index: 1000;
  background: var(--color-cream);
  border-bottom: 1px solid var(--color-border);
}

.nav-wrap {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-sm) var(--space-md);
  max-width: var(--max-width);
  margin: 0 auto;
}

.logo {
  font-family: var(--font-heading);
  font-weight: 700;
  font-size: 1.3rem;
  color: var(--color-forest);
}
.logo span { color: var(--color-gold-dark); }

.nav-links {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
}

.nav-links a {
  font-weight: 500;
  font-size: 0.95rem;
  color: var(--color-charcoal);
  transition: var(--transition);
  position: relative;
}
.nav-links a:hover { color: var(--color-leaf); }

.nav-links a.active { color: var(--color-forest); font-weight: 700; }

.nav-cta {
  background: var(--color-forest);
  color: var(--color-white) !important;
  padding: 0.65rem 1.4rem;
  border-radius: 50px;
  font-weight: 600 !important;
}
.nav-cta:hover { background: var(--color-leaf); }

.nav-toggle {
  display: none;
  flex-direction: column;
  gap: 5px;
  z-index: 1100;
}
.nav-toggle span {
  width: 26px;
  height: 2px;
  background: var(--color-forest);
  transition: var(--transition);
}

/* ---------- Footer ---------- */
.site-footer {
  background: var(--color-forest);
  color: var(--color-sage);
  padding: var(--space-xl) 0 var(--space-md);
}

.footer-grid {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  gap: var(--space-lg);
  padding-bottom: var(--space-lg);
  border-bottom: 1px solid rgba(255,255,255,0.15);
}

.footer-grid h4 {
  color: var(--color-white);
  font-size: 1rem;
  margin-bottom: var(--space-sm);
}

.footer-grid p, .footer-grid a {
  color: #C9D6CC;
  font-size: 0.9rem;
  display: block;
  margin-bottom: 0.6rem;
  transition: var(--transition);
}
.footer-grid a:hover { color: var(--color-gold); }

.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: var(--space-md);
  font-size: 0.85rem;
  color: #9CB0A0;
  flex-wrap: wrap;
  gap: var(--space-sm);
}

.social-links { display: flex; gap: var(--space-sm); }
.social-links a {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: rgba(255,255,255,0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-white) !important;
}
.social-links a:hover { background: var(--color-gold); }

/* ---------- Cards (shared base) ---------- */
.card {
  background: var(--color-white);
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: var(--transition);
}
.card:hover { box-shadow: var(--shadow-hover); transform: translateY(-4px); }

/* ---------- Forms (shared base) ---------- */
.form-group { margin-bottom: var(--space-md); }

.form-group label {
  display: block;
  font-weight: 600;
  font-size: 0.9rem;
  margin-bottom: 0.4rem;
  color: var(--color-forest);
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 0.8rem 1rem;
  border: 1.5px solid var(--color-border);
  border-radius: 8px;
  font-family: var(--font-body);
  font-size: 0.95rem;
  background: var(--color-white);
  transition: var(--transition);
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--color-leaf);
}

.form-group textarea { resize: vertical; min-height: 120px; }

/* ---------- Responsive ---------- */
@media (max-width: 900px) {
  .grid-4 { grid-template-columns: repeat(2, 1fr); }
  .grid-3 { grid-template-columns: repeat(2, 1fr); }
  .footer-grid { grid-template-columns: 1fr 1fr; }
}

@media (max-width: 768px) {
  .nav-toggle { display: flex; }

  .nav-links {
    position: fixed;
    top: 0;
    right: -100%;
    width: 75%;
    max-width: 320px;
    height: 100vh;
    background: var(--color-forest);
    flex-direction: column;
    justify-content: center;
    align-items: flex-start;
    padding: var(--space-xl) var(--space-lg);
    transition: right 0.3s ease;
  }
  .nav-links.open { right: 0; }
  .nav-links a { color: var(--color-white); font-size: 1.1rem; }
  .nav-links a.active { color: var(--color-gold); }
  .nav-cta { background: var(--color-gold); color: var(--color-forest) !important; }

  .grid-2, .grid-3, .grid-4 { grid-template-columns: 1fr; }
  .footer-grid { grid-template-columns: 1fr; }
  .footer-bottom { flex-direction: column; align-items: flex-start; }
}
"""

# ---------- js/components.js ----------
js_content = """// ============================================
// SHARED NAV + FOOTER INJECTOR
// The African Dream Foundation
// ============================================

function renderHeader(activePage) {
  const links = [
    { href: "index.html", label: "Home", key: "home" },
    { href: "about.html", label: "About", key: "about" },
    { href: "programs.html", label: "Programs", key: "programs" },
    { href: "impact.html", label: "Impact", key: "impact" },
    { href: "get-involved.html", label: "Get Involved", key: "get-involved" },
    { href: "contact.html", label: "Contact", key: "contact" }
  ];

  const linksHTML = links.map(function(link) {
    const activeClass = link.key === activePage ? " active" : "";
    return '<a href="' + link.href + '" class="' + activeClass.trim() + '">' + link.label + '</a>';
  }).join("");

  const headerHTML =
    '<header class="site-header">' +
      '<div class="nav-wrap">' +
        '<a href="index.html" class="logo">African Dream <span>Foundation</span></a>' +
        '<nav class="nav-links" id="navLinks">' +
          linksHTML +
          '<a href="donate.html" class="nav-cta">Donate</a>' +
        '</nav>' +
        '<button class="nav-toggle" id="navToggle" aria-label="Toggle menu">' +
          '<span></span><span></span><span></span>' +
        '</button>' +
      '</div>' +
    '</header>';

  document.getElementById("site-header").innerHTML = headerHTML;

  const toggle = document.getElementById("navToggle");
  const nav = document.getElementById("navLinks");
  toggle.addEventListener("click", function() {
    nav.classList.toggle("open");
  });
}

function renderFooter() {
  const year = new Date().getFullYear();

  const footerHTML =
    '<footer class="site-footer">' +
      '<div class="container">' +
        '<div class="footer-grid">' +
          '<div>' +
            '<h4>African Dream Foundation</h4>' +
            '<p>Building brighter futures across Ghana through education, health, youth empowerment, and community development.</p>' +
          '</div>' +
          '<div>' +
            '<h4>Quick Links</h4>' +
            '<a href="about.html">About Us</a>' +
            '<a href="programs.html">Our Programs</a>' +
            '<a href="impact.html">Our Impact</a>' +
            '<a href="donate.html">Donate</a>' +
          '</div>' +
          '<div>' +
            '<h4>Get Involved</h4>' +
            '<a href="get-involved.html">Volunteer</a>' +
            '<a href="donate.html">Give Monthly</a>' +
            '<a href="contact.html">Partner With Us</a>' +
          '</div>' +
          '<div>' +
            '<h4>Contact</h4>' +
            '<p>Accra, Ghana</p>' +
            '<p>info@africandreamfoundation.org</p>' +
            '<div class="social-links">' +
              '<a href="#" aria-label="Facebook">f</a>' +
              '<a href="#" aria-label="Instagram">ig</a>' +
              '<a href="#" aria-label="X">x</a>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="footer-bottom">' +
          '<p>&copy; ' + year + ' The African Dream Foundation. All rights reserved.</p>' +
          '<p>Registered NGO — Ghana</p>' +
        '</div>' +
      '</div>' +
    '</footer>';

  document.getElementById("site-footer").innerHTML = footerHTML;
}
"""

os.makedirs("css", exist_ok=True)
os.makedirs("js", exist_ok=True)

with open("css/style.css", "w") as f:
    f.write(css_content)

with open("js/components.js", "w") as f:
    f.write(js_content)

print("✅ css/style.css created (" + str(len(css_content)) + " chars)")
print("✅ js/components.js created (" + str(len(js_content)) + " chars)")
