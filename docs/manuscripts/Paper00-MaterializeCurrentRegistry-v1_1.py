#!/usr/bin/env python3
"""Generate the only stable TeX entry points from a selected source manifest.
Use --prepare before builds; --finalize after a converged build; --check for read-only verification.
The manifest must explicitly designate active files, not simply the highest version of every paper.
"""
import argparse, hashlib, json, re
from pathlib import Path

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,content):p.write_text(content,encoding='utf8')
def jwrite(p,d):write(p,json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def versioned(root,pattern):
    found=[(tuple(map(int,m.groups())),p) for p in root.iterdir() if (m:=re.fullmatch(pattern,p.name))]
    if not found:raise ValueError('Missing release manifest')
    return max(found)[1]
def select(root,manifest=None):
    if manifest:return root/manifest
    pointer=root/'Paper00-CurrentSource.json'
    if pointer.exists():return root/json.loads(pointer.read_text())['manifest']
    return versioned(root,r'Paper00-CurrentSourceManifest-v(\d+)_(\d+)\.json')
def materialize(root,manifest=None,phase='check'):
    mf=select(root,manifest); m=json.loads(mf.read_text()); active=m['active_source_papers']; macro=m['macro']; mp=root/macro['file']; text=mp.read_text()
    if sha(mp)!=macro['sha256']:raise ValueError('macro hash mismatch')
    reg=re.search(r'\\clist_const:Nn\s+\\c_bh_current_papers_clist\s*\{([^}]+)\}',text)
    ids=[x.strip() for x in reg.group(1).split(',')]; imports=re.findall(r'\\BHExternalRefs\{(Paper\d+[A-Z])\}',text)
    if len(ids)!=len(set(ids)) or set(ids)!=set(active) or sorted(ids)!=sorted(imports):raise ValueError('macro logical imports and active manifest disagree')
    for ident,r in active.items():
        src=root/r['source_file'];
        if not src.name.startswith(ident+'-') or sha(src)!=r['source_sha256']:raise ValueError('source binding mismatch: '+ident)
        if src.read_text().count(r'\input{Paper00-SharedMacro.tex}')!=1:raise ValueError('shared entry mismatch: '+ident)
    bindings='% Generated from selected source manifest; do not edit.\n'+''.join(f'\\BHBindPaper{{{k}}}{{{Path(active[k]["source_file"]).stem}}}\n' for k in ids)
    shim='% Generated stable entry point. Do not edit; materialize from selected release.\n\\input{'+macro['file']+'}\n'
    generated={macro['entrypoint']:shim,macro['binding_file']:bindings}
    for name,value in generated.items():
        path=root/name
        if phase=='check':
            if not path.exists() or path.read_text()!=value:raise ValueError('stale generated file: '+name)
        else:write(path,value)
    if phase!='check':
        macro['entrypoint_sha256']=sha(root/macro['entrypoint']);macro['binding_sha256']=sha(root/macro['binding_file']);jwrite(mf,m)
        jwrite(root/'Paper00-CurrentSource.json',{'manifest':mf.name,'sha256':sha(mf)})
    if phase=='prepare':return {'manifest':mf.name,'papers':len(ids),'phase':phase,'note':'Seed filtered AUX from a prior release if needed; refresh after each pass.'}
    alias_file=root/m['active_xref_manifest']; historical=[]
    # Historical AUX is intentionally excluded from active imports and is preserved separately.
    for f in sorted((root/'xref').glob('*HistoricalOnly.aux')):historical.append({'xref_name':f.name,'sha256':sha(f),'scope':'HISTORICAL_M8_ONLY'})
    entries=[]; current=set()
    for ident in ids:
        r=active[ident]; stem=Path(r['source_file']).stem; raw=root/(stem+'.aux'); dest=root/'xref'/(stem+'.aux'); current.add(dest.name)
        if not raw.exists():raise ValueError('missing built AUX: '+stem)
        filtered=b'\n'.join(x for x in raw.read_bytes().splitlines() if x.startswith(b'\\newlabel{'))+b'\n'
        if phase=='finalize':dest.write_bytes(filtered)
        elif not dest.exists() or dest.read_bytes()!=filtered:raise ValueError('stale filtered AUX: '+stem)
        if r['pdf']!=stem+'.pdf' or not (root/r['pdf']).exists():raise ValueError('PDF binding mismatch: '+ident)
        if phase=='check' and sha(root/r['pdf'])!=r['pdf_sha256']:raise ValueError('PDF hash mismatch: '+ident)
        entries.append({'xref_name':dest.name,'sha256':sha(dest),'scope':'CURRENT_GENERATED_FILTERED_AUX'})
    unexpected=[f.name for f in (root/'xref').glob('*.aux') if f.name not in current and f.name not in {r['xref_name'] for r in historical}]
    if unexpected:raise ValueError('obsolete current AUX aliases must be explicitly archived/removed: '+str(unexpected))
    alias={'current_framework':m['release'],'macro':macro['file'],'current_papers':[active[k]['source_file'] for k in ids],'historical_M8_physical_premise':False,'source_macro_registry_compatibility':'Logical IDs resolve through generated current stems. No active compatibility aliases.','current_source_aliases':[],'entries':entries+historical}
    if phase=='finalize':jwrite(alias_file,alias)
    elif json.loads(alias_file.read_text())!=alias:raise ValueError('alias manifest mismatch')
    if phase=='check':
        pointer=root/'Paper00-CurrentSource.json'
        if pointer.exists() and manifest is None and json.loads(pointer.read_text())!={'manifest':mf.name,'sha256':sha(mf)}:raise ValueError('stale active source pointer')
        if sha(root/macro['entrypoint'])!=macro['entrypoint_sha256'] or sha(root/macro['binding_file'])!=macro['binding_sha256']:raise ValueError('generated binding hash mismatch')
    return {'manifest':mf.name,'papers':len(ids),'active_aux':len(entries),'historical_aux':len(historical),'phase':phase}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--manifest');g=p.add_mutually_exclusive_group();g.add_argument('--prepare',action='store_true');g.add_argument('--finalize',action='store_true');a=p.parse_args();print(json.dumps(materialize(a.root,a.manifest,'prepare' if a.prepare else 'finalize' if a.finalize else 'check'),indent=2))
