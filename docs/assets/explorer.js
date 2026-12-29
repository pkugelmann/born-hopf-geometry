/* Static, client-side research index. No servers, third-party search or telemetry. */
(function(){'use strict';
const d=window.BH_EXPLORER, root=document.getElementById('explore-results');
if(!d||!root)return;
const $=id=>document.getElementById(id), E=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const version = value => String(value ?? '').replaceAll('_', '.');
const sourceEdition = version(d.sourceRelease);
const integrationEdition = version(d.integrationRelease);
const notes = {
 labels: `Source locators point to the ${sourceEdition} author edition. The filter selects labels introduced in ${integrationEdition}.`,
 nodes: `Canonical nodes come from DAG Atlas ${version(d.dagRelease)}. Current anchors link to the ${sourceEdition} source where the label exists.`,
 obligations: 'Each interface or reviewed issue refers to its original evidence and stated scope.',
 audits: `Reports in Proof Chain Audits ${version(d.auditsRelease)} retain their recorded source versions.`,
 diagrams: 'These diagrams retain the owner snapshot recorded by the S³ Structure Network.'
};
const kinds=[['labels','Source labels',d.counts.anchors],['nodes','DAG nodes',d.counts.canonicalNodes],['obligations','Proof obligations',d.counts.obligations],['audits','Audit reports',d.counts.reports],['diagrams','Geometry diagrams',d.counts.diagrams]];
const params=new URLSearchParams(location.search);
let kind=kinds.some(k=>k[0]===params.get('type'))?params.get('type'):'labels';
const q=$('explore-q'),paper=$('explore-paper'),latest=$('explore-latest'),count=$('explore-count'),buttons=$('explore-types');
const latestBox = $('explore-latest-box');
const sourceNote = $('explore-source-note');
q.value=params.get('q')||'';
latest.checked=params.get('latest')==='1';
const papers=[...new Set(d.labels.map(x=>x.paper))].sort((a,b)=>{let aa=a.match(/\d+/),bb=b.match(/\d+/);return Number(aa?.[0])-Number(bb?.[0])||a.localeCompare(b)});
paper.innerHTML='<option value="">All papers</option>'+papers.map(p=>`<option value="${E(p)}">${E(p.replace('Paper','Paper '))}</option>`).join('');
if(papers.includes(params.get('paper')))paper.value=params.get('paper');
buttons.innerHTML=kinds.map(k=>`<button class="filter-pill" type="button" data-kind="${k[0]}" aria-controls="explore-results">${E(k[1])}<small>${k[2].toLocaleString()}</small></button>`).join('');
const currentSource=x=>x&&x.file?`https://github.com/pkugelmann/born-hopf-geometry/blob/${encodeURIComponent(sourceEdition)}/docs/manuscripts/${encodeURIComponent(x.file)}#L${encodeURIComponent(x.line||1)}`:'';
const manuscript=p=>`paper.html?paper=${encodeURIComponent(p)}`;
const printedReference = value => String(value).replace(/^\{([^{}]+)\}$/, '$1');
const paperLink=p=>papers.includes(p)?`<a href="${manuscript(p)}">${E(p)}</a>`:'';
const cards={
 labels:x=>`<article class="explorer-card"><div class="paper-code">${E(x.paper)} · ${x.new?`<span class="edge-new">Added in ${E(integrationEdition)}</span>`:'source label'} · line ${E(x.line)}</div><h3>${E(x.title||x.id)}</h3>${x.title?`<p class="id-string">${E(x.id)}</p>`:''}${x.reference_number?`<p>Printed reference ${E(printedReference(x.reference_number))}</p>`:''}<div class="explorer-links">${paperLink(x.paper)}<a href="${currentSource(x)}" target="_blank" rel="noopener" aria-label="View current TeX line for ${E(x.id)} (opens in a new tab)">View current TeX line ↗</a></div></article>`,
 nodes:x=>`<article class="explorer-card"><div class="paper-code">${E(x.paper)} · ${E(x.type||'node')} · ${x.current_anchor?'current anchor':'historical graph node'}</div><h3>${E(x.title||x.id)}</h3><p class="id-string">${E(x.id)}</p><div class="explorer-links">${paperLink(x.paper)}${x.current_anchor?`<a href="${currentSource({file:x.source_file,line:x.source_line})}" target="_blank" rel="noopener" aria-label="Current source for ${E(x.id)} (opens in a new tab)">Current source ↗</a>`:''}</div></article>`,
 obligations:x=>`<article class="explorer-card"><div class="paper-code">${E(x.paper)}${x.edition?` · ${E(version(x.edition))}`:''}</div><h3>${E(x.id)}</h3><p>${E(x.description)}</p><p class="id-string">${E(String(x.status??'').replaceAll('_',' '))}</p><div class="explorer-links">${paperLink(x.paper)}<a href="${E(x.href||'verification.html')}" aria-label="Evidence record for ${E(x.id)}">Evidence record →</a></div></article>`,
 audits:x=>`<article class="explorer-card"><div class="paper-code">${E(x.paper)} · original report</div><h3>${E(x.name.replace(/\.md$/,''))}</h3><p>The report records its source version and proof scope.</p><div class="explorer-links">${paperLink(x.paper)}<a href="${E(x.href)}" aria-label="Read audit ${E(x.name.replace(/\.md$/,''))}">Read audit ↗</a></div></article>`,
 diagrams(x) {
  const name = E(x.title || x.name);
  const path = `geometry/${encodeURIComponent(x.file)}`;
  const description = x.description ? `<p>${E(x.description)}</p>` : '';
  return `<article class="explorer-card explorer-diagram">
   <h3>${name}</h3>
   <img src="${path}" loading="lazy" alt="${description ? '' : name}">
   ${description}
   <div class="explorer-links"><a href="${path}" target="_blank" rel="noopener" aria-label="Open diagram: ${name} (opens in a new tab)">Open diagram ↗</a></div>
  </article>`;
 }
};
let cache={};
function searchable(x){return [x.id,x.title,x.name,x.paper,x.description,x.status,x.type,x.file,x.recorded_source,x.reference_number].filter(Boolean).join(' ').toLowerCase()}
function syncUrl(){const u=new URL(location.href);u.searchParams.set('type',kind);if(q.value.trim())u.searchParams.set('q',q.value.trim());else u.searchParams.delete('q');if(paper.value)u.searchParams.set('paper',paper.value);else u.searchParams.delete('paper');if(latest.checked&&kind==='labels')u.searchParams.set('latest','1');else u.searchParams.delete('latest');history.replaceState(null,'',u)}
function render(){
 const term=q.value.trim().toLowerCase(), selected=paper.value;
 if(!cache[kind])cache[kind]=d[kind].map(x=>({...x,_search:searchable(x)}));
 const rows=cache[kind].filter(x=>(!selected||x.paper===selected)&&(!term||x._search.includes(term))&&(!(kind==='labels'&&latest.checked)||x.new));
 const matches=rows.length,view=rows.slice(0,80);
 const status = matches.toLocaleString() + (matches === 1 ? ' match' : ' matches') + (matches > 80 ? ' · showing first 80' : '');
 root.innerHTML=matches?view.map(cards[kind]).join(''):'<div class="empty">No matching records. Try fewer terms, clear the paper filter, or choose another index.</div>';
 [...buttons.querySelectorAll('button')].forEach(el=>{const yes=el.dataset.kind===kind;el.classList.toggle('active',yes);el.setAttribute('aria-pressed',String(yes))});
 latestBox.hidden = kind !== 'labels';
 if (sourceNote.textContent !== notes[kind]) sourceNote.textContent = notes[kind];
 if (count.textContent !== status) count.textContent = status;
 syncUrl();
}
buttons.addEventListener('click',e=>{const b=e.target.closest('button[data-kind]');if(!b||kind===b.dataset.kind)return;kind=b.dataset.kind;render()});
q.addEventListener('input',render);paper.addEventListener('change',render);latest.addEventListener('change',render);
$('explore-clear').addEventListener('click',()=>{q.value='';paper.value='';latest.checked=false;render()});
render();
})();
