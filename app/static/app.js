async function fetchLanding() {
  const response = await fetch("/api/landing");
  if (!response.ok) {
    throw new Error("Failed to load landing content");
  }
  return response.json();
}

function getSectionMap(sections) {
  return sections.reduce((acc, item) => {
    acc[item.key] = item;
    return acc;
  }, {});
}

function getImageMap(images) {
  return images.reduce((acc, item) => {
    acc[item.key] = item.link;
    return acc;
  }, {});
}

function renderLanding(data) {
  const root = document.getElementById("app");
  const sections = getSectionMap(data.sections || []);
  const images = getImageMap(data.images || []);
  const year = new Date().getFullYear();

  const statCards = (data.stat_cards || [])
    .map(
      (item) => `
        <article class="panel stat-card">
          <div class="stat-head">
            <div class="stat-logo">${item.logo_url ? `<img src="${item.logo_url}" alt="${item.logo_alt || item.description || ""}">` : ""}</div>
            <div class="stat-number">${item.number || ""}</div>
          </div>
          <p>${item.description || ""}</p>
        </article>
      `
    )
    .join("");

  const cases = (data.case_cards || [])
    .map(
      (item) => `
        <article class="panel case-card">
          <div class="case-media">
            ${item.image_url ? `<img src="${item.image_url}" alt="${item.heading || ""}">` : ""}
          </div>
          <div class="case-body">
            <div class="case-type">${item.project_type || ""}</div>
            <h3>${item.heading || ""}</h3>
            <p class="case-copy">${item.description || ""}</p>
            <div class="case-metrics">
              ${(item.features || [])
                .map((feature) => `<span class="feature-pill">${feature.text || ""}</span>`)
                .join("")}
            </div>
            ${item.link_url ? `<a class="case-link" href="${item.link_url}" target="_blank" rel="noreferrer">${item.link_text || item.link_url}</a>` : ""}
          </div>
        </article>
      `
    )
    .join("");

  const partners = (data.partners || [])
    .map((item) => `<span class="partner-pill">${item.text || ""}</span>`)
    .join("");

  const socials = (data.social_networks || [])
    .map(
      (item) => `
        <a class="social-pill" href="${item.url || "#"}" target="_blank" rel="noreferrer">
          ${item.label || item.platform || ""}
        </a>
      `
    )
    .join("");

  root.innerHTML = `
    <header class="navbar">
      <a class="brand" href="#hero">
        <div class="brand-mark">M</div>
        <div class="brand-copy">
          Monte Group
          <small>${sections.hero?.tag || "IT outsourcing company"}</small>
        </div>
      </a>
      <nav class="nav-links">
        <a href="#about">About us</a>
        <a href="#projects">Projects</a>
        <a href="#team">Team</a>
        <a href="#contact">Contact</a>
      </nav>
      <a class="cta cta-primary" href="#contact">Discuss project</a>
    </header>

    <main class="page-shell">
      <section class="hero" id="hero">
        <div class="panel hero-copy">
          <span class="eyebrow">${sections.hero?.tag || "IT outsourcing company"}</span>
          <h1>${sections.hero?.heading || ""}</h1>
          <p>${sections.hero?.description || ""}</p>
          <div class="hero-actions">
            <a class="cta cta-primary" href="#contact">Discuss project</a>
            <a class="cta cta-ghost" href="#projects">View cases</a>
          </div>
        </div>
        <div class="panel hero-visual">
          <div class="hero-visual-card">
            ${images.hero_illustration ? `<img src="${images.hero_illustration}" alt="Hero illustration">` : ""}
          </div>
        </div>
      </section>

      <section class="stats-grid">
        ${statCards}
      </section>

      <section class="section-shell" id="about">
        <div class="section-header">
          <span class="eyebrow">${sections.about?.tag || "About us"}</span>
          <h2>${sections.about?.heading || ""}</h2>
          <p class="section-copy">${sections.about?.description || ""}</p>
        </div>
        <div class="about-grid">
          <div class="panel about-copy">
            <div class="feature-list">
              <span class="feature-pill">AI agents</span>
              <span class="feature-pill">Business automation</span>
              <span class="feature-pill">Turnkey products</span>
              <span class="feature-pill">Product strategy</span>
            </div>
            <p class="section-copy">
              We build landing pages, internal systems, bots, and digital services with a visual language close to the current MonteGroup website: dark glass surfaces, lime accents, large typography, and structured content blocks.
            </p>
          </div>
          <div class="panel about-visual">
            ${images.about_illustration ? `<img src="${images.about_illustration}" alt="About illustration">` : ""}
          </div>
        </div>
      </section>

      <section class="section-shell" id="projects">
        <div class="section-header">
          <span class="eyebrow">${sections.projects?.tag || "Our projects"}</span>
          <h2>${sections.projects?.heading || ""}</h2>
          <p class="section-copy">${sections.projects?.description || ""}</p>
        </div>
        <div class="cases-grid">
          ${cases}
        </div>
      </section>

      <section class="section-shell" id="partners">
        <div class="section-header">
          <span class="eyebrow">${sections.partners?.tag || "Trusted by"}</span>
          <h2>${sections.partners?.heading || ""}</h2>
          <p class="section-copy">${sections.partners?.description || ""}</p>
        </div>
        <div class="partners-strip">
          ${partners}
        </div>
      </section>

      <section class="section-shell" id="team">
        <div class="section-header">
          <span class="eyebrow">${sections.team?.tag || "Team"}</span>
          <h2>${sections.team?.heading || ""}</h2>
          <p class="section-copy">${sections.team?.description || ""}</p>
        </div>
        <div class="team-grid">
          <div class="panel team-copy-box">
            <div class="team-points">
              <div class="team-point">
                <strong>10+ specialists on the team</strong>
                <span class="team-copy">A coordinated team of developers, designers, analysts, and managers.</span>
              </div>
              <div class="team-point">
                <strong>Remote-first, result-driven</strong>
                <span class="team-copy">Flexible execution model with a strong focus on delivery.</span>
              </div>
              <div class="team-point">
                <strong>MVP launch in 4-6 weeks</strong>
                <span class="team-copy">Fast validation of product hypotheses and launch cadence.</span>
              </div>
            </div>
          </div>
          <div class="panel team-visual">
            ${images.team_photo ? `<img src="${images.team_photo}" alt="Team illustration">` : ""}
          </div>
        </div>
      </section>

      <section class="section-shell" id="contact">
        <div class="section-header">
          <span class="eyebrow">${sections.contact?.tag || "Contact"}</span>
          <h2>${sections.contact?.heading || ""}</h2>
          <p class="section-copy">${sections.contact?.description || ""}</p>
        </div>
        <div class="contact-grid">
          <div class="panel contact-copy-box">
            <div class="contact-stack">
              <div class="contact-item">
                <span>Email</span>
                <a href="mailto:hello@montegroup.kz">hello@montegroup.kz</a>
              </div>
              <div class="contact-item">
                <span>Telegram</span>
                <a href="https://t.me/montegroup" target="_blank" rel="noreferrer">@montegroup</a>
              </div>
            </div>
            <div class="contact-map">
              ${images.world_map ? `<img src="${images.world_map}" alt="World map">` : ""}
            </div>
          </div>
          <div class="panel contact-form">
            <form>
              <input type="text" placeholder="Your name *">
              <input type="text" placeholder="Company">
              <input type="text" placeholder="Email or Telegram *">
              <textarea placeholder="Describe your task"></textarea>
              <button class="cta cta-primary" type="button">Discuss project</button>
              <p class="fine-print">By clicking the button, you agree to the privacy policy.</p>
            </form>
          </div>
        </div>
      </section>
    </main>

    <footer class="page-shell site-footer">
      <div class="panel footer-grid">
        <div>
          <div class="brand-copy">
            <strong>Monte Group</strong>
            <p class="footer-copy">IT outsourcing company. We build turnkey technologies and create the future today.</p>
          </div>
        </div>
        <div class="footer-column">
          <h4>Navigation</h4>
          <div class="footer-links">
            <a href="#about">About us</a>
            <a href="#projects">Projects</a>
            <a href="#team">Team</a>
            <a href="#contact">Contact</a>
          </div>
        </div>
        <div class="footer-column">
          <h4>Social</h4>
          <div class="social-list">
            ${socials}
          </div>
        </div>
      </div>
      <div class="footer-bottom">© ${year} MonteGroup. Test frontend for admin content.</div>
    </footer>
  `;
}

async function init() {
  try {
    const data = await fetchLanding();
    renderLanding(data);
  } catch (error) {
    document.getElementById("app").innerHTML = `<div class="loading-screen">${error.message}</div>`;
  }
}

init();
