import os

def replace_and_report(filepath, replacements):
    if not os.path.exists(filepath):
        print("⚠️  " + filepath + " not found, skipping")
        return
    with open(filepath, "r") as f:
        content = f.read()

    for label, old, new in replacements:
        if old in content:
            content = content.replace(old, new)
            print("✅ [" + filepath + "] removed fake content: " + label)
        else:
            print("⚠️  [" + filepath + "] pattern not found (may already be fixed): " + label)

    with open(filepath, "w") as f:
        f.write(content)

PLACEHOLDER_CARD = '''<div class="placeholder-content">
      <span class="placeholder-tag">Placeholder</span>
      <p>{msg}</p>
    </div>'''

# ============================================================
# INDEX.HTML
# ============================================================
index_replacements = [
    ("fabricated trust-strip stats",
     '''<div class="trust-item">
      <h3 data-count="12000">0</h3>
      <p>Lives Directly Impacted</p>
    </div>
    <div class="trust-item">
      <h3 data-count="48">0</h3>
      <p>Communities Reached</p>
    </div>
    <div class="trust-item">
      <h3 data-count="6">0</h3>
      <p>Years of Grassroots Work</p>
    </div>
    <div class="trust-item">
      <h3 data-count="90">0</h3>
      <p>% of Funds to Programs</p>
    </div>''',
     '''<div class="placeholder-content full-width">
      <span class="placeholder-tag">Placeholder</span>
      <p>Add your real impact numbers here (lives impacted, communities reached, years active, % of funds to programs).</p>
    </div>'''),

    ("fabricated impact story cards (Ama / Kojokrom / Kwame)",
     '''<div class="grid grid-3">
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Education</p>
          <h3>Ama's Story</h3>
          <p>A scholarship kept Ama in school through JHS &mdash; now she's headed to nursing training college.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Community Development</p>
          <h3>Clean Water in Kojokrom</h3>
          <p>A new borehole cut a 2-hour daily walk for water down to two minutes.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Youth Empowerment</p>
          <h3>Kwame's Workshop</h3>
          <p>A small business grant turned a carpentry apprenticeship into a thriving workshop employing five people.</p>
        </div>
      </div>
    </div>''',
     '''<div class="grid grid-3">
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real story: who was helped, what changed, and how.</p>
        </div>
      </div>
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real story: who was helped, what changed, and how.</p>
        </div>
      </div>
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real story: who was helped, what changed, and how.</p>
        </div>
      </div>
    </div>'''),
]
replace_and_report("index.html", index_replacements)

# ============================================================
# ABOUT.HTML
# ============================================================
about_replacements = [
    ("fabricated founding story",
     '''<p>
          The African Dream Foundation began as a small group of volunteers responding
          to a single request from a rural community outside Kumasi: help us access clean water.
          What followed was six years of listening first and building second &mdash; expanding from
          one borehole project into a Ghana-wide organization working across education, health,
          youth empowerment, and community development.
        </p>
        <p>
          We're still guided by the same principle that started it all: communities know what
          they need. Our job is to listen, resource, and walk alongside them &mdash; not to arrive
          with a pre-built solution.
        </p>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add your organization's real founding story here &mdash; how it started, who started it, and what's happened since.</p>
        </div>'''),

    ("fabricated 'Our Approach' card + grid-3",
     '''<div class="grid grid-3">
      <div class="card value-card">
        <h3>Our Mission</h3>''',
     '''<div class="grid grid-2">
      <div class="card value-card">
        <h3>Our Mission</h3>'''),

    ("fabricated 'Our Approach' card body",
     '''<div class="card value-card">
        <h3>Our Approach</h3>
        <p>Community-led design. Local partnership. Transparent reporting. We measure success by what outlasts our involvement, not by what we build.</p>
      </div>
    </div>''',
     '''</div>'''),

    ("fabricated team members grid",
     '''<div class="grid grid-4">
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Ama Owusu</h3>
        <p class="team-role">Executive Director</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Kwabena Mensah</h3>
        <p class="team-role">Programs Director</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Efua Asante</h3>
        <p class="team-role">Community Partnerships Lead</p>
      </div>
      <div class="team-card">
        <div class="image-placeholder team-photo">Photo</div>
        <h3>Kofi Boateng</h3>
        <p class="team-role">Finance &amp; Operations</p>
      </div>
    </div>''',
     '''<div class="placeholder-content">
      <span class="placeholder-tag">Placeholder</span>
      <p>Add your real team members here &mdash; names, roles, and photos.</p>
    </div>'''),
]
replace_and_report("about.html", about_replacements)

# ============================================================
# PROGRAMS.HTML
# ============================================================
programs_replacements = [
    ("fabricated Education activity list",
     '''<ul class="program-list">
          <li>Scholarship funding for JHS &amp; SHS students</li>
          <li>School supply &amp; uniform distribution</li>
          <li>Community literacy &amp; after-school programs</li>
          <li>Teacher training partnerships</li>
        </ul>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>List your real Education program activities here.</p>
        </div>'''),

    ("fabricated Health activity list",
     '''<ul class="program-list">
          <li>Mobile health outreach clinics</li>
          <li>Maternal &amp; child health education</li>
          <li>Malaria prevention &amp; supply distribution</li>
          <li>Community health worker training</li>
        </ul>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>List your real Health &amp; Wellness program activities here.</p>
        </div>'''),

    ("fabricated Youth Empowerment activity list",
     '''<ul class="program-list">
          <li>Vocational &amp; trade skills training</li>
          <li>Small business &amp; entrepreneurship grants</li>
          <li>One-on-one mentorship programs</li>
          <li>Digital literacy workshops</li>
        </ul>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>List your real Youth Empowerment program activities here.</p>
        </div>'''),

    ("fabricated Community Development activity list",
     '''<ul class="program-list">
          <li>Borehole &amp; clean water access projects</li>
          <li>Sanitation infrastructure</li>
          <li>Agricultural &amp; livelihood support</li>
          <li>Community-led project planning</li>
        </ul>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>List your real Community Development program activities here.</p>
        </div>'''),
]
replace_and_report("programs.html", programs_replacements)

# ============================================================
# IMPACT.HTML
# ============================================================
impact_replacements = [
    ("fabricated metrics band",
     '''<div class="trust-item">
      <h3 data-count="12000">0</h3>
      <p>Lives Directly Impacted</p>
    </div>
    <div class="trust-item">
      <h3 data-count="48">0</h3>
      <p>Communities Reached</p>
    </div>
    <div class="trust-item">
      <h3 data-count="1200">0</h3>
      <p>Students Supported</p>
    </div>
    <div class="trust-item">
      <h3 data-count="30">0</h3>
      <p>Clean Water Projects</p>
    </div>''',
     '''<div class="placeholder-content full-width">
      <span class="placeholder-tag">Placeholder</span>
      <p>Add your real impact numbers here (lives impacted, communities reached, students supported, projects completed).</p>
    </div>'''),

    ("fabricated featured story (Ama)",
     '''<p class="eyebrow">Featured Story &mdash; Education</p>
        <h2>Ama's Story: From Dropout Risk to Nursing College</h2>
        <p>
          At 14, Ama was weeks from leaving school &mdash; her family couldn't
          cover fees after a difficult harvest season. A scholarship through
          our Education program kept her enrolled through JHS and SHS.
          Today, she's in her first year of nursing training college in
          Kumasi, and mentors two younger scholarship recipients in her
          hometown.
        </p>
        <p class="story-quote">"I used to think my education ended with my father's harvest. Now I'm going to be the one taking care of my community's health."</p>''',
     '''<p class="eyebrow">Featured Story</p>
        <h2>Add A Real Featured Story</h2>
        <div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>Share a real, detailed story of someone your programs have helped.</p>
        </div>'''),

    ("fabricated case study cards",
     '''<div class="grid grid-3">
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Community Development</p>
          <h3>Clean Water in Kojokrom</h3>
          <p>A new borehole cut a 2-hour daily walk for water down to two minutes for 400+ residents.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Youth Empowerment</p>
          <h3>Kwame's Workshop</h3>
          <p>A small business grant turned a carpentry apprenticeship into a thriving workshop employing five people.</p>
        </div>
      </div>
      <div class="card impact-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <p class="eyebrow">Health &amp; Wellness</p>
          <h3>Mobile Clinic Reaches Nkwanta</h3>
          <p>Our first mobile health outreach screened over 300 residents and referred 40 for follow-up care.</p>
        </div>
      </div>
    </div>''',
     '''<div class="grid grid-3">
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real case study: program area, what happened, and the outcome.</p>
        </div>
      </div>
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real case study: program area, what happened, and the outcome.</p>
        </div>
      </div>
      <div class="card impact-card placeholder-card">
        <div class="image-placeholder small">Photo</div>
        <div class="impact-card-body">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add a real case study: program area, what happened, and the outcome.</p>
        </div>
      </div>
    </div>'''),

    ("fabricated testimonials",
     '''<div class="grid grid-3">
      <div class="card testimonial-card">
        <p class="testimonial-text">"They didn't just build the well and leave. They trained us to maintain it ourselves. That's the difference."</p>
        <p class="testimonial-author">&mdash; Community Elder, Kojokrom</p>
      </div>
      <div class="card testimonial-card">
        <p class="testimonial-text">"My daughter is the first in our family to finish senior high school. That scholarship changed our family's story."</p>
        <p class="testimonial-author">&mdash; Parent, Scholarship Program</p>
      </div>
      <div class="card testimonial-card">
        <p class="testimonial-text">"As a partner organization, their transparency around fund use is what made us comfortable co-funding projects."</p>
        <p class="testimonial-author">&mdash; Partner Organization</p>
      </div>
    </div>''',
     '''<div class="grid grid-3">
      <div class="card testimonial-card placeholder-card">
        <span class="placeholder-tag">Placeholder</span>
        <p class="testimonial-text">Add a real quote from someone you've worked with.</p>
        <p class="testimonial-author">&mdash; Name, Role</p>
      </div>
      <div class="card testimonial-card placeholder-card">
        <span class="placeholder-tag">Placeholder</span>
        <p class="testimonial-text">Add a real quote from someone you've worked with.</p>
        <p class="testimonial-author">&mdash; Name, Role</p>
      </div>
      <div class="card testimonial-card placeholder-card">
        <span class="placeholder-tag">Placeholder</span>
        <p class="testimonial-text">Add a real quote from someone you've worked with.</p>
        <p class="testimonial-author">&mdash; Name, Role</p>
      </div>
    </div>'''),
]
replace_and_report("impact.html", impact_replacements)

# ============================================================
# DONATE.HTML
# ============================================================
donate_replacements = [
    ("fabricated fund allocation percentages",
     '''<ul class="allocation-list">
          <li><span>Programs</span><strong>90%</strong></li>
          <li><span>Operations</span><strong>7%</strong></li>
          <li><span>Admin</span><strong>3%</strong></li>
        </ul>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>Add your real fund allocation breakdown here.</p>
        </div>'''),

    ("fabricated 'what GHS 100 does' claim",
     '''<p>Covers a month of school supplies for one child, or contributes toward a household's clean water access.</p>''',
     '''<div class="placeholder-content">
          <span class="placeholder-tag">Placeholder</span>
          <p>Describe what a specific donation amount really funds.</p>
        </div>'''),
]
replace_and_report("donate.html", donate_replacements)

# ============================================================
# CONTACT.HTML
# ============================================================
contact_replacements = [
    ("fabricated phone number",
     '''<div class="contact-detail">
          <h4>Phone</h4>
          <p>+233 XX XXX XXXX</p>
        </div>''',
     '''<div class="contact-detail">
          <h4>Phone</h4>
          <p class="placeholder-inline">[Add real phone number]</p>
        </div>'''),

    ("fabricated email",
     '''<div class="contact-detail">
          <h4>Email</h4>
          <p>info@africandreamfoundation.org</p>
        </div>''',
     '''<div class="contact-detail">
          <h4>Email</h4>
          <p class="placeholder-inline">[Add real email address]</p>
        </div>'''),

    ("fabricated office hours",
     '''<div class="contact-detail">
          <h4>Office Hours</h4>
          <p>Monday &ndash; Friday, 9:00 AM &ndash; 5:00 PM GMT</p>
        </div>''',
     '''<div class="contact-detail">
          <h4>Office Hours</h4>
          <p class="placeholder-inline">[Add real office hours]</p>
        </div>'''),

    ("unconfirmed office address",
     '''<div class="contact-detail">
          <h4>Office</h4>
          <p>Accra, Ghana</p>
        </div>''',
     '''<div class="contact-detail">
          <h4>Office</h4>
          <p class="placeholder-inline">[Add real office address]</p>
        </div>'''),
]
replace_and_report("contact.html", contact_replacements)

# ============================================================
# JS/COMPONENTS.JS (shared footer)
# ============================================================
components_replacements = [
    ("fabricated footer address",
     '''            'p><\/p'.replace(chr(92)+"'",chr(92)+"'") if False else "__unused__"''',
     '''__unused__'''),
]
# (address/email fix handled directly below via targeted string ops on the JS source)
if os.path.exists("js/components.js"):
    with open("js/components.js", "r") as f:
        comp = f.read()

    changed = 0
    old_addr = "'<p>Accra, Ghana</p>' +"
    new_addr = "'<p class=\"placeholder-inline\">[Add real address]</p>' +"
    if old_addr in comp:
        comp = comp.replace(old_addr, new_addr)
        changed += 1
        print("✅ [js/components.js] removed fake content: footer address")
    else:
        print("⚠️  [js/components.js] footer address pattern not found")

    old_email = "'<p>info@africandreamfoundation.org</p>' +"
    new_email = "'<p class=\"placeholder-inline\">[Add real email address]</p>' +"
    if old_email in comp:
        comp = comp.replace(old_email, new_email)
        changed += 1
        print("✅ [js/components.js] removed fake content: footer email")
    else:
        print("⚠️  [js/components.js] footer email pattern not found")

    old_reg = "'<p>Registered NGO — Ghana</p>' +"
    new_reg = "'<p class=\"placeholder-inline\">[Confirm legal / registration status]</p>' +"
    if old_reg in comp:
        comp = comp.replace(old_reg, new_reg)
        changed += 1
        print("✅ [js/components.js] removed fake content: registration claim")
    else:
        print("⚠️  [js/components.js] registration claim pattern not found")

    with open("js/components.js", "w") as f:
        f.write(comp)

    print("--- js/components.js: " + str(changed) + "/3 footer items fixed ---")

# ============================================================
# CSS: placeholder styling
# ============================================================
placeholder_css = """

/* ============================================
   PLACEHOLDER CONTENT STYLING
   (Marks anything not yet confirmed by the client)
   ============================================ */

.placeholder-content {
  background: repeating-linear-gradient(45deg, #FFF8E8, #FFF8E8 10px, #FFF3D6 10px, #FFF3D6 20px);
  border: 2px dashed var(--color-gold);
  border-radius: 8px;
  padding: var(--space-md);
  color: #8A7440;
}

.placeholder-content p { color: #8A7440; font-style: italic; margin: 0; }

.placeholder-content.full-width { text-align: center; }

.placeholder-tag {
  display: inline-block;
  background: var(--color-gold);
  color: var(--color-forest);
  font-size: 0.7rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 4px;
  margin-bottom: 0.4rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.placeholder-card .placeholder-tag { margin: var(--space-md) var(--space-md) 0; }

.placeholder-inline {
  color: #8A7440;
  font-style: italic;
  font-weight: 500 !important;
}
"""

with open("css/style.css", "a") as f:
    f.write(placeholder_css)

print("✅ placeholder styling appended to css/style.css")
print("--- Fake content removal complete ---")
