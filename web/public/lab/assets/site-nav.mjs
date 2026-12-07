/* Centralized site navigation, 4-stage research flow bar, and unified footer for proof.eni6ma.net */

const FLOW_STAGES = [
  { key: 'home', step: '01', label: 'Overview', sub: 'The Shannon argument', rel: '' },
  { key: 'lab', step: '02', label: 'Interactive Lab', sub: 'Run live 10K WASM proofs', rel: 'lab/' },
  { key: 'performance', step: '03', label: 'Performance', sub: '22.73 µs & OpenSSL baselines', rel: 'ieee-nist/performance.html' },
  { key: 'archive', step: '04', label: 'Proof Archive', sub: '52-page papers & SHA-256 kit', rel: 'ieee-nist/' }
];

function detectPage() {
  const p = (location.pathname || '/').replace(/index\.html$/, '');
  if (p.includes('/ieee-nist/performance')) return { key: 'performance', base: '../' };
  if (p.includes('/ieee-nist')) return { key: 'archive', base: '../' };
  if (p.includes('/lab')) return { key: 'lab', base: '../' };
  return { key: 'home', base: './' };
}

function hrefFor(base, rel) {
  if (!rel) return base;
  return base + rel;
}

export function mountSiteNav() {
  const { key, base } = detectPage();

  // 1. Centralize top <header class="top"> navigation
  const header = document.querySelector('header.top');
  if (header && !header.dataset.siteNavMounted) {
    header.dataset.siteNavMounted = '1';
    const navLinks = [
      { label: 'Overview', href: hrefFor(base, ''), active: key === 'home' },
      { label: 'Performance', href: hrefFor(base, 'ieee-nist/performance.html'), active: key === 'performance' },
      { label: 'Proof & Evidence', href: hrefFor(base, 'ieee-nist/#package'), active: false },
      { label: 'IEEE/NIST Archive', href: hrefFor(base, 'ieee-nist/'), active: key === 'archive' },
      { label: 'GitHub', href: 'https://github.com/eni6ma/itpok-observation-lab', active: false },
      { label: 'Pass+', href: 'https://eni6ma.com/pass-plus', active: false },
      { label: 'Open the lab', href: hrefFor(base, 'lab/'), active: key === 'lab', primary: true }
    ];
    const inner = header.querySelector('.top-inner');
    if (inner) {
      inner.innerHTML = `<a class="brand" href="${hrefFor(base, '')}" aria-label="ENI6MA research home">Pass<span class="plus">+</span><small>Research lab</small></a><nav aria-label="Primary navigation">${navLinks.map(item => `<a${item.primary ? ' class="button primary"' : ''} href="${item.href}"${item.active ? ' aria-current="page"' : ''}>${item.label}</a>`).join('')}</nav>`;
    }
  }

  // 2. Insert consistent 4-stage research flow bar at top of <main> and Next-Stage footer card
  const main = document.querySelector('main#main, main.wrap, main');
  if (main && !main.dataset.siteFlowMounted) {
    main.dataset.siteFlowMounted = '1';
    const idx = Math.max(0, FLOW_STAGES.findIndex(s => s.key === key));
    const flow = document.createElement('nav');
    flow.className = 'site-flow';
    flow.setAttribute('aria-label', 'Research site flow');
    flow.innerHTML = FLOW_STAGES.map((st, i) => {
      const current = i === idx;
      return `<a class="site-flow-step${current ? ' is-current' : ''}" href="${hrefFor(base, st.rel)}"${current ? ' aria-current="step"' : ''}><span class="site-flow-num">${st.step}</span><span><strong>${st.label}</strong><small>${st.sub}</small></span></a>`;
    }).join('');
    main.prepend(flow);

    const prev = FLOW_STAGES[idx - 1];
    const next = FLOW_STAGES[idx + 1] || FLOW_STAGES[0];
    const nextCard = document.createElement('section');
    nextCard.className = 'site-next-card';
    nextCard.setAttribute('aria-label', 'Continue through the research portal');
    nextCard.innerHTML = `<div><span class="eyebrow">Site Journey · Stage ${FLOW_STAGES[idx].step} of 04</span><h3>Continue: ${next.label}</h3><p class="sub">${next.sub}</p></div><div class="site-next-actions">${prev ? `<a class="button" href="${hrefFor(base, prev.rel)}">← ${prev.label}</a>` : ''}<a class="button primary" href="${hrefFor(base, next.rel)}">Next: ${next.label} →</a></div>`;
    main.append(nextCard);
  }

  // 3. Centralize unified site <footer>
  const footer = document.querySelector('footer.footer');
  if (footer && !footer.dataset.siteFooterMounted) {
    footer.dataset.siteFooterMounted = '1';
    footer.innerHTML = `<div><span>© ENI6MA · ITPoK Observation Laboratory · Public Proof Record</span><span><a href="${hrefFor(base, '')}">Overview</a> · <a href="${hrefFor(base, 'lab/')}">Interactive Lab</a> · <a href="${hrefFor(base, 'ieee-nist/performance.html')}">Performance</a> · <a href="${hrefFor(base, 'ieee-nist/#package')}">Proof &amp; Evidence</a> · <a href="${hrefFor(base, 'ieee-nist/')}">IEEE/NIST Archive</a> · <a href="https://github.com/eni6ma/itpok-observation-lab">GitHub</a> · <a href="https://eni6ma.com/pass-plus">Pass+</a> · <a href="https://www.http6.org/">HTTP6</a></span></div>`;
  }
}

if (typeof document !== 'undefined') {
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountSiteNav, { once: true });
  else mountSiteNav();
}
