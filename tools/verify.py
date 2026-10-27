"""Local-only sourcekit integrity and structural checks; Python standard library."""
import pathlib,json,hashlib,re,collections,urllib.parse
R=pathlib.Path(__file__).resolve().parents[1]
m=json.loads((R/'manifest.json').read_text());errors=[];notes=[]
for f in m['files']:
 p=R/f['path'];b=p.read_bytes()
 if hashlib.sha256(b).hexdigest()!=f['sha256']:errors.append('sha256 '+f['path'])
 if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=f['git_blob']:errors.append('blob '+f['path'])
active=list((R/'.claude/skills').glob('*/SKILL.md'));names=[]
for p in active:
 s=p.read_text(); fm=re.match(r'^---\n(.*?)\n---\n',s,re.S)
 if not fm:errors.append('frontmatter '+str(p));continue
 name=re.search(r'^name: ([a-z0-9-]+)$',fm[1],re.M)
 if not name or name[1]!=p.parent.name:errors.append('name '+str(p))
 else:names.append(name[1])
 if 'disable-model-invocation: true' not in fm[1]:errors.append('invocation '+str(p))
 if re.search(r'(?m)^(hooks|allowed-tools):|!`',s):errors.append('active injection '+str(p))
if len(names)!=len(set(names)):errors.append('duplicate active name')
upstream_frontmatter=[]
for f in m['files']:
 if f['path'].endswith('SKILL.md.txt'):
  s=(R/f['path']).read_text();fm=re.match(r'^---\n(.*?)\n---',s,re.S)
  upstream_frontmatter.append({'path':f['path'],'has_frontmatter':bool(fm),'has_name':bool(fm and re.search(r'^name:',fm[1],re.M)),'active':False})
for p in R.rglob('*'):
 if '.git' in p.parts:continue
 if p.is_symlink():errors.append('symlink '+str(p))
 if not p.is_file():continue
 if not p.resolve().is_relative_to(R):errors.append('escape '+str(p))
 if p.suffix in ['.pem','.key'] or p.name.startswith('.env'):errors.append('sensitive filename '+str(p))
 s=p.read_text()
 # Match credential formats, not variable names or instructional examples.
 if re.search(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',s):errors.append('credential pattern '+str(p))
 if p.suffix in ['.md','.html'] and 'sources' not in p.relative_to(R).parts:
  targets=re.findall(r'\]\(([^)]+)\)',s) if p.suffix=='.md' else re.findall(r'(?:href|src)="([^"]+)"',s)
  for t in targets:
   if re.match(r'\w+:|#',t):continue
   q=(p.parent/urllib.parse.unquote(t.split('#')[0])).resolve()
   if not q.exists():errors.append('broken internal link '+str(p.relative_to(R))+' -> '+t)
# Proposed CSS contrast, WCAG luminance calculation.
def lum(h):
 cs=[int(h[i:i+2],16)/255 for i in (1,3,5)];return sum(w*(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c,w in zip(cs,[.2126,.7152,.0722]))
pairs=[('#171717','#ffffff'),('#525252','#ffffff'),('#ffffff','#262626'),('#525252','#e5e5e5')]
contrast=[{'foreground':a,'background':b,'ratio':round((max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05),2)} for a,b in pairs]
for x in contrast:
 if x['ratio']<4.5:errors.append('contrast '+str(x))
result={'passed':not errors,'errors':errors,'active_wrappers':len(active),'source_files_verified':len(m['files']),'upstream_skills':len(upstream_frontmatter),'upstream_frontmatter':upstream_frontmatter,'contrast':contrast,'limits':['Static structural checks only; no Claude runtime/import/sync, browser rendering or React compilation performed.','Upstream snapshots are incomplete reference entries, not activated packages.','Secret scan checks known credential patterns; no personal workspace files were inputs.'],'local_network_required':False}
(R/'review/validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='upstream_frontmatter'},indent=2))
raise SystemExit(bool(errors))
