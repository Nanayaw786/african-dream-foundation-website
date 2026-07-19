import os

# ============================================
# 1. js/slider.js — reusable vanilla JS slider
# ============================================
slider_js = """// ============================================
// SLIDER.JS — lightweight, dependency-free carousel
// Supports: arrow buttons, dot navigation, touch swipe
// ============================================

function initSliders() {
  const sliders = document.querySelectorAll('.slider');

  sliders.forEach(function(slider) {
    const track = slider.querySelector('.slider-track');
    const slides = slider.querySelectorAll('.slider-slide');
    const prevBtn = slider.querySelector('.slider-arrow-left');
    const nextBtn = slider.querySelector('.slider-arrow-right');
    const dotsWrap = slider.querySelector('.slider-dots');

    if (!track || slides.length === 0) return;

    let currentIndex = 0;
    const total = slides.length;

    // Build dots dynamically
    if (dotsWrap) {
      dotsWrap.innerHTML = '';
      for (let i = 0; i < total; i++) {
        const dot = document.createElement('button');
        dot.classList.add('slider-dot');
        dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
        if (i === 0) dot.classList.add('active');
        dot.addEventListener('click', function() {
          goToSlide(i);
        });
        dotsWrap.appendChild(dot);
      }
    }

    function updateSlider() {
      track.style.transform = 'translateX(-' + (currentIndex * 100) + '%)';
      if (dotsWrap) {
        const dots = dotsWrap.querySelectorAll('.slider-dot');
        dots.forEach(function(dot, i) {
          dot.classList.toggle('active', i === currentIndex);
        });
      }
    }

    function goToSlide(index) {
      currentIndex = (index + total) % total;
      updateSlider();
    }

    function nextSlide() { goToSlide(currentIndex + 1); }
    function prevSlide() { goToSlide(currentIndex - 1); }

    if (nextBtn) nextBtn.addEventListener('click', nextSlide);
    if (prevBtn) prevBtn.addEventListener('click', prevSlide);

    // Touch swipe support
    let touchStartX = 0;
    let touchEndX = 0;

    track.addEventListener('touchstart', function(e) {
      touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });

    track.addEventListener('touchend', function(e) {
      touchEndX = e.changedTouches[0].screenX;
      const diff = touchStartX - touchEndX;
      if (Math.abs(diff) > 40) {
        if (diff > 0) nextSlide();
        else prevSlide();
      }
    }, { passive: true });

    // Keyboard support when slider is focused
    slider.setAttribute('tabindex', '0');
    slider.addEventListener('keydown', function(e) {
      if (e.key === 'ArrowRight') nextSlide();
      if (e.key === 'ArrowLeft') prevSlide();
    });

    updateSlider();
  });
}

document.addEventListener('DOMContentLoaded', initSliders);
"""

with open("js/slider.js", "w") as f:
    f.write(slider_js)

print("✅ js/slider.js created")

# ============================================
# 2. Slider CSS
# ============================================
slider_css = """

/* ============================================
   SLIDER COMPONENT
   ============================================ */

.slider {
  position: relative;
  max-width: 720px;
  margin: 0 auto;
  outline: none;
}

.slider-viewport {
  overflow: hidden;
  border-radius: var(--radius);
}

.slider-track {
  display: flex;
  transition: transform 0.4s ease;
}

.slider-slide {
  flex: 0 0 100%;
  width: 100%;
}

.slider-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--color-white);
  color: var(--color-forest);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.3rem;
  box-shadow: var(--shadow);
  transition: var(--transition);
  z-index: 5;
}
.slider-arrow:hover { background: var(--color-gold); }

.slider-arrow-left { left: -21px; }
.slider-arrow-right { right: -21px; }

.slider-dots {
  display: flex;
  justify-content: center;
  gap: 0.5rem;
  margin-top: var(--space-sm);
}

.slider-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: rgba(255,255,255,0.35);
  transition: var(--transition);
}
.slider-dot.active { background: var(--color-gold); width: 22px; border-radius: 5px; }

/* Dark-background context (trust-strip) needs light dot default */
.trust-strip .slider-dot { background: rgba(255,255,255,0.3); }
.trust-strip .slider-dot.active { background: var(--color-gold); }

/* Light-background context (placeholder on white/cream sections) needs dark dot default */
.section:not(.trust-strip) .slider-dot { background: rgba(31,61,43,0.2); }
.section:not(.trust-strip) .slider-dot.active { background: var(--color-gold); }

@media (max-width: 600px) {
  .slider { max-width: 100%; padding: 0 var(--space-md); }
  .slider-arrow-left { left: -6px; }
  .slider-arrow-right { right: -6px; }
  .slider-arrow { width: 36px; height: 36px; font-size: 1.1rem; }
}
"""

with open("css/style.css", "a") as f:
    f.write(slider_css)

print("✅ slider styles appended to css/style.css")

# ============================================
# 3. Build the slider markup (4 stat placeholder slides)
# ============================================
def build_stat_slider(labels):
    slides_html = ""
    for label in labels:
        slides_html += """
        <div class="slider-slide">
          <div class="placeholder-content full-width">
            <span class="placeholder-tag">Placeholder</span>
            <p>""" + label + """</p>
          </div>
        </div>"""

    return """<div class="slider">
      <div class="slider-viewport">
        <div class="slider-track">""" + slides_html + """
        </div>
      </div>
      <button class="slider-arrow slider-arrow-left" aria-label="Previous stat">&lsaquo;</button>
      <button class="slider-arrow slider-arrow-right" aria-label="Next stat">&rsaquo;</button>
      <div class="slider-dots"></div>
    </div>"""

stat_labels = [
    "Add your real number of lives impacted.",
    "Add your real number of communities reached.",
    "Add your real number of years active.",
    "Add your real % of funds that go directly to programs."
]

slider_markup = build_stat_slider(stat_labels)

# ---------- Apply to index.html ----------
if os.path.exists("index.html"):
    with open("index.html", "r") as f:
        idx = f.read()

    old_block = '''<div class="placeholder-content full-width">
      <span class="placeholder-tag">Placeholder</span>
      <p>Add your real impact numbers here (lives impacted, communities reached, years active, % of funds to programs).</p>
    </div>'''

    if old_block in idx:
        idx = idx.replace(old_block, slider_markup)
        with open("index.html", "w") as f:
            f.write(idx)
        print("✅ index.html: trust-strip converted to slider")
    else:
        print("⚠️  index.html: placeholder block not found as expected")

    # add slider.js script tag if not present
    if 'src="js/slider.js"' not in idx:
        with open("index.html", "r") as f:
            idx = f.read()
        idx = idx.replace('<script src="js/main.js"></script>', '<script src="js/main.js"></script>\\n<script src="js/slider.js"></script>')
        with open("index.html", "w") as f:
            f.write(idx)
        print("✅ index.html: slider.js script tag added")

# ---------- Apply to impact.html ----------
if os.path.exists("impact.html"):
    with open("impact.html", "r") as f:
        imp = f.read()

    old_block2 = '''<div class="placeholder-content full-width">
      <span class="placeholder-tag">Placeholder</span>
      <p>Add your real impact numbers here (lives impacted, communities reached, students supported, projects completed).</p>
    </div>'''

    stat_labels2 = [
        "Add your real number of lives impacted.",
        "Add your real number of communities reached.",
        "Add your real number of students supported.",
        "Add your real number of clean water projects completed."
    ]
    slider_markup2 = build_stat_slider(stat_labels2)

    if old_block2 in imp:
        imp = imp.replace(old_block2, slider_markup2)
        with open("impact.html", "w") as f:
            f.write(imp)
        print("✅ impact.html: metrics band converted to slider")
    else:
        print("⚠️  impact.html: placeholder block not found as expected")

    if 'src="js/slider.js"' not in imp:
        with open("impact.html", "r") as f:
            imp = f.read()
        imp = imp.replace('<script src="js/main.js"></script>', '<script src="js/main.js"></script>\\n<script src="js/slider.js"></script>')
        with open("impact.html", "w") as f:
            f.write(imp)
        print("✅ impact.html: slider.js script tag added")

print("--- Slider integration complete ---")
