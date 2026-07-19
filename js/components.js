// ============================================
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
            '<p class="placeholder-inline">[Add real address]</p>' +
            '<p class="placeholder-inline">[Add real email address]</p>' +
            '<div class="social-links">' +
              '<a href="#" aria-label="Facebook">f</a>' +
              '<a href="#" aria-label="Instagram">ig</a>' +
              '<a href="#" aria-label="X">x</a>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="footer-bottom">' +
          '<p>&copy; ' + year + ' The African Dream Foundation. All rights reserved.</p>' +
          '<p class="placeholder-inline">[Confirm legal / registration status]</p>' +
        '</div>' +
      '</div>' +
    '</footer>';

  document.getElementById("site-footer").innerHTML = footerHTML;
}
