// ============================================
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
