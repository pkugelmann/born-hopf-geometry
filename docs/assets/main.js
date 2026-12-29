(function(){"use strict";
 const data=window.BH_CATALOG||{papers:[],volumes:[]};
 const $=id=>document.getElementById(id);
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const searchText = value => String(value).normalize('NFKC').replace(/[‐‑‒–—−]/g, '-').toLowerCase();
 const pdf=(p)=>esc(p.pdf),src=(p)=>esc(p.source);
 function renderCatalog() {
  const root = $('paper-catalog');
  if (!root) return;

  const search = $('paper-search');
  const filters = $('paper-filters');
  const count = $('paper-count');
  const params = new URLSearchParams(location.search);
  let volume = params.get('volume') || 'all';
  if (!data.volumes.some(item => item.key === volume)) volume = 'all';

  filters.innerHTML = [{key:'all'}, ...data.volumes].map(item => {
   const title = item.key === 'all' ? 'All volumes' : 'Volume ' + esc(item.key);
   return `<button class="filter-pill" type="button" data-volume="${esc(item.key)}" aria-controls="paper-catalog" aria-pressed="false">${title}</button>`;
  }).join('');

  function render() {
   const term = searchText(search.value).trim();
   const matches = data.papers.filter(paper => {
    const inVolume = volume === 'all' || paper.volume === volume;
    const searchable = searchText([paper.code, paper.label, paper.title, paper.description, paper.volume].join(' '));
    return inVolume && searchable.includes(term);
   });

   root.innerHTML = matches.length ? matches.map(paper => {
    const title = esc(paper.title);
    const links = [
     `<a href="${pdf(paper)}" target="_blank" rel="noopener" aria-label="PDF for ${title} (opens in a new tab)">PDF ↗</a>`,
     `<a href="${src(paper)}" download aria-label="LaTeX source for ${title}">LaTeX ↓</a>`
    ];
    if (paper.audit) links.push(`<a href="${esc(paper.audit)}" aria-label="Versioned audit for ${title}">Versioned audit →</a>`);
    return `<article class="paper-card">
     <span class="paper-code">${esc(paper.label)} · v${esc(paper.pdfVersion)}</span>
     <h3><a href="paper.html?paper=${encodeURIComponent(paper.code)}">${title}</a></h3>
     <p>${esc(paper.description)}</p>
     <div class="paper-foot"><span class="meta">${paper.pages} pages</span><span class="links">${links.join('')}</span></div>
    </article>`;
   }).join('') : '<div class="empty">No current manuscripts match. Try a shorter search, a different volume, or <a class="micro-link" href="#historical-material">browse historical material</a>.</div>';

   filters.querySelectorAll('button').forEach(button => {
    const pressed = button.dataset.volume === volume;
    button.classList.toggle('active', pressed);
    button.setAttribute('aria-pressed', String(pressed));
   });

   const status = `${matches.length} of ${data.papers.length} manuscripts`;
   if (count.textContent !== status) count.textContent = status;
  }

  filters.addEventListener('click', event => {
   const button = event.target.closest('button[data-volume]');
   if (!button || volume === button.dataset.volume) return;
   volume = button.dataset.volume;
   const url = new URL(location.href);
   if (volume === 'all') url.searchParams.delete('volume');
   else url.searchParams.set('volume', volume);
   history.replaceState(null, '', url);
   render();
  });
  search.addEventListener('input', render);
  render();
 }
 function detail(){let root=$('paper-detail');if(!root)return;const id=new URLSearchParams(location.search).get('paper');const p=data.papers.find(x=>x.code===id);if(!p){$('detail-title').textContent='Paper not found';$('detail-subtitle').textContent='Select a manuscript from the library.';root.innerHTML='<a class="btn btn-primary" href="papers.html">Browse papers →</a>';return}
  document.title=p.label+' · '+p.title+' · Born–Hopf Geometry';$('detail-id').textContent=p.label;$('detail-title').textContent=p.title;$('detail-subtitle').textContent=p.description;
  root.innerHTML=`<div><div class="eyebrow">Manuscript summary</div><p class="lede">${esc(p.description)}</p><h2 style="font-size:2rem;margin-top:45px">Source &amp; proof context</h2><p>The exact ${esc(p.label)} PDF and TeX files are from the ${esc(data.release)} author edition. For definitions, assumptions and theorem scope, use the manuscript. The <a href="downloads.html">complete source archive</a> includes the shared files needed to build it.</p><div class="actions"><a href="${pdf(p)}" target="_blank" rel="noopener" class="btn btn-primary">Read PDF ↗</a><a href="${src(p)}" download class="btn btn-secondary">Get LaTeX ↓</a></div><div class="notice" style="margin-top:48px"><strong>Proof context</strong> ${p.audit?`<a href="${esc(p.audit)}">Read the versioned proof-chain audit</a> for its source and scope.`:'Review the framework-wide verification ledger and explicit premises.'}</div></div><aside><div class="spec-table"><dl><dt>Paper</dt><dd>${esc(p.label)}</dd><dt>Volume</dt><dd>${esc(p.volume)}</dd><dt>Released version</dt><dd>v${esc(p.pdfVersion)}</dd><dt>PDF pages</dt><dd>${p.pages}</dd><dt>Author edition</dt><dd>${esc(data.release)}</dd><dt>Source SHA-256</dt><dd><code>${esc(p.sourceSha256)}</code></dd><dt>PDF SHA-256</dt><dd><code>${esc(p.pdfSha256)}</code></dd></dl></div><div class="action-stack" style="margin-top:15px">${p.audit?`<a href="${esc(p.audit)}" class="btn btn-secondary">View proof audit →</a>`:''}<a href="research.html?type=labels&paper=${encodeURIComponent(p.code)}" class="btn btn-secondary">Source labels →</a><a href="verification.html" class="btn btn-secondary">Verification index →</a></div></aside><section class="pdf-preview"><h2>Read the manuscript</h2><p>Browse the current paper here, or open the PDF in a separate tab for full-screen reading.</p><div class="actions pdf-preview-actions"><a class="btn btn-secondary" target="_blank" rel="noopener" href="${pdf(p)}">Open full PDF in a new tab ↗</a></div><iframe class="pdf-frame" loading="lazy" title="${esc(p.label)}: ${esc(p.title)} PDF manuscript" src="${pdf(p)}#toolbar=1"></iframe></section>`;
 }
 document.addEventListener('DOMContentLoaded',()=>{renderCatalog();detail()});
})();
