#!/usr/bin/env python3
"""Version-independent series build: materialize, seed, converge, finalize registry.
Requires pdflatex; use --bibtex to refresh bibliographies. New release packaging and
proof audits are separate. Manifest is explicit authority; filenames are not guessed.
"""
import argparse,concurrent.futures,importlib.util,json,subprocess,hashlib,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
def latest(pattern):return max((tuple(map(int,m.groups())),f) for f in HERE.glob('*.py') if (m:=re.fullmatch(pattern,f.name)))[1]
spec=importlib.util.spec_from_file_location('registry',latest(r'Paper00-MaterializeCurrentRegistry-v(\d+)_(\d+)\.py'));reg=importlib.util.module_from_spec(spec);spec.loader.exec_module(reg)
def run(root,manifest=None,jobs=4,max_passes=5,bibtex=False):
 mf=reg.select(root,manifest);reg.materialize(root,mf.name,'prepare');m=json.loads(mf.read_text());rows=m['active_source_papers'];files=[root/v['source_file'] for v in rows.values()];xref=root/'xref';xref.mkdir(exist_ok=True)
 current={f.stem+'.aux' for f in files}; obsolete=[x for x in xref.glob('*.aux') if x.name not in current and 'HistoricalOnly' not in x.name]
 if obsolete:raise ValueError('Archive obsolete AUX aliases before rebuilding: '+', '.join(x.name for x in obsolete))
 def refresh():
  changed=[]
  for f in files:
   aux=f.with_suffix('.aux');dest=xref/aux.name
   if not aux.exists():continue
   b=b'\n'.join(l for l in aux.read_bytes().splitlines() if l.startswith(b'\\newlabel{'))+b'\n'
   if not dest.exists() or dest.read_bytes()!=b:dest.write_bytes(b);changed.append(f.name)
  return changed
 refresh()
 def build(f):
  p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',f.name],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.STDOUT)
  if p.returncode:raise RuntimeError(f'pdflatex failed: {f.name}; see {f.stem}.log')
 def bib(f):
  if '\\bibdata{' not in f.with_suffix('.aux').read_text(errors='replace'):return
  subprocess.run(['bibtex',f.stem],cwd=root,check=True,stdout=subprocess.DEVNULL)
 for n in range(1,max_passes+1):
  with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
   list(ex.map(build,files))
   if n==1 and bibtex:list(ex.map(bib,files))
  changed=refresh();print(f'pass {n}: {len(changed)} filtered AUX changed',flush=True)
  warnings={f.name:[x for x in f.with_suffix('.log').read_text(errors='replace').splitlines() if re.search(r'undefined (references|citations)|(?:Reference|Citation).*undefined|multiply[- ]defined|Label\(s\) may have changed|Rerun to get cross-references',x,re.I)] for f in files}
  if n>=2 and not changed and not any(warnings.values()):break
 else:raise RuntimeError('Series did not converge; inspect logs')
 for k,r in rows.items():
  pdf=root/r['pdf'];r['pdf_sha256']=reg.sha(pdf)
  info=subprocess.check_output(['pdfinfo',str(pdf)],text=True);r['pdf_pages']=int(re.search(r'^Pages:\s*(\d+)',info,re.M).group(1))
 reg.jwrite(mf,m);reg.materialize(root,mf.name,'finalize');return reg.materialize(root,mf.name,'check')
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--root',type=Path,default=HERE);a.add_argument('--manifest');a.add_argument('--jobs',type=int,default=4);a.add_argument('--max-passes',type=int,default=5);a.add_argument('--bibtex',action='store_true');x=a.parse_args();print(json.dumps(run(x.root,x.manifest,x.jobs,x.max_passes,x.bibtex),indent=2))
