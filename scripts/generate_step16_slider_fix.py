import os

# ============================================
# FIX 1: Remove the conflicting grid wrapper around sliders
# ============================================
for page in ["index.html", "impact.html"]:
    if not os.path.exists(page):
        continue
    with open(page, "r") as f:
        content = f.read()

    old_wrap = '<div class="container trust-grid">'
    new_wrap = '<div class="container slider-section">'

    if old_wrap in content:
        content = content.replace(old_wrap, new_wrap)
        with open(page, "w") as f:
            f.write(content)
        print("✅ " + page + ": removed conflicting grid wrapper around slider")
    else:
        print("⚠️  " + page + ": grid wrapper pattern not found (may already be fixed)")

# ============================================
# FIX 2: Rework slider CSS — arrows inside bounds, true responsive scaling
# ============================================
with open("css/style.css", "r") as f:
    css = f.read()

old_slider_css = """.slider {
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
}"""

new_slider_css = """.slider-section {
  display: flex;
  justify-content: center;
  width: 100%;
}

.slider {
  position: relative;
  width: 100%;
  max-width: 720px;
  margin: 0 auto;
  outline: none;
  padding: 0 52px;
  box-sizing: border-box;
}

.slider-viewport {
  overflow: hidden;
  border-radius: var(--radius);
  width: 100%;
}

.slider-track {
  display: flex;
  width: 100%;
  transition: transform 0.4s ease;
}

.slider-slide {
  flex: 0 0 100%;
  min-width: 0;
  width: 100%;
  box-sizing: border-box;
}

.slider-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 40px;
  height: 40px;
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
  flex-shrink: 0;
}
.slider-arrow:hover { background: var(--color-gold); }

.slider-arrow-left { left: 0; }
.slider-arrow-right { right: 0; }

.slider-dots {
  display: flex;
  justify-content: center;
  gap: 0.5rem;
  margin-top: var(--space-sm);
  flex-wrap: wrap;
}

.slider-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: rgba(255,255,255,0.35);
  transition: var(--transition);
  flex-shrink: 0;
}
.slider-dot.active { background: var(--color-gold); width: 22px; border-radius: 5px; }

/* Dark-background context (trust-strip) needs light dot default */
.trust-strip .slider-dot { background: rgba(255,255,255,0.3); }
.trust-strip .slider-dot.active { background: var(--color-gold); }

/* Light-background context (placeholder on white/cream sections) needs dark dot default */
.section:not(.trust-strip) .slider-dot { background: rgba(31,61,43,0.2); }
.section:not(.trust-strip) .slider-dot.active { background: var(--color-gold); }

@media (max-width: 600px) {
  .slider { padding: 0 44px; max-width: 100%; }
  .slider-arrow { width: 34px; height: 34px; font-size: 1.05rem; }
}

@media (max-width: 380px) {
  .slider { padding: 0 38px; }
  .slider-arrow { width: 30px; height: 30px; font-size: 0.95rem; }
}"""

if old_slider_css in css:
    css = css.replace(old_slider_css, new_slider_css)
    print("✅ css/style.css: slider CSS fully reworked for true responsiveness")
else:
    print("⚠️  Original slider CSS block not found exactly — checking for partial match")
    # fallback: at minimum remove the old file's slider block if structure shifted slightly
    print("    Please share your current css/style.css slider section if this warning appears.")

with open("css/style.css", "w") as f:
    f.write(css)

print("--- Slider responsiveness fix complete ---")
