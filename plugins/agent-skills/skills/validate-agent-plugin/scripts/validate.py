#!/usr/bin/env python3
"""Static, standard-library validation of Agent Plugins 1.0 plus PMCR-O policy."""
import argparse,json,re,sys
from pathlib import Path
NAME=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
PNAME=re.compile(r'^[a-z0-9]+(?:[.-][a-z0-9]+)*$')
ALLOWED={'$schema','name','version','description','author','homepage','repository','license','keywords','extensions'}
ORDER=['Purpose','When to Use','When Not to Use','Inputs','Deliverables','Workflow','Validation','Pitfalls','Resources']
def obj(p):
 try:return json.loads(p.read_text(encoding='utf-8'))
 except Exception as e:raise ValueError(f'{p}: JSON read failed: {e}')
def frontmatter(p):
 text=p.read_text(encoding='utf-8');parts=text.split('---',2)
 if len(parts)<3 or parts[0].strip():raise ValueError('missing YAML frontmatter')
 head={}
 for line in parts[1].strip().splitlines():
  if not line.strip() or line.startswith((' ','#')):continue
  if ':' not in line:raise ValueError('invalid frontmatter line')
  k,v=line.split(':',1);head[k.strip()]=v.strip().strip('"\'')
 return head,parts[2]
def main():
 p=argparse.ArgumentParser();p.add_argument('root');a=p.parse_args();r=Path(a.root).resolve();errors=[];count=0
 def err(m):errors.append(m)
 try:m=obj(r/'plugin.json')
 except Exception as e:print('FAIL',e);return 1
 if not isinstance(m,dict):err('plugin.json must be an object');m={}
 if m.get('$schema')!='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':err('plugin schema mismatch')
 if not isinstance(m.get('name'),str) or len(m.get('name',''))>64 or not PNAME.fullmatch(m['name']):err('plugin name invalid')
 for x in set(m)-ALLOWED:err(f'unknown manifest field: {x}')
 if 'version' in m and (not isinstance(m['version'],str) or not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?',m['version'])):err('version invalid')
 ext=m.get('extensions',{})
 if not isinstance(ext,dict):err('extensions must be object');ext={}
 d=r/'skills'
 for skill in sorted(d.iterdir()) if d.is_dir() else []:
  if not skill.is_dir() or not (skill/'SKILL.md').exists():continue
  count+=1
  try:h,body=frontmatter(skill/'SKILL.md')
  except Exception as e:err(f'{skill.name}: {e}');continue
  if not NAME.fullmatch(skill.name) or len(skill.name)>64 or h.get('name')!=skill.name:err(f'{skill.name}: invalid/mismatched skill name')
  if not h.get('description') or len(h.get('description',''))>1024:err(f'{skill.name}: missing/long description')
  # PMCR-O stricter policy, not required by Agent Skills spec.
  for sub in ('scripts','references','assets'):
   sd=skill/sub
   if not sd.is_dir() or not any(f.is_file() for f in sd.rglob('*')):err(f'{skill.name}: PMCR-O requires populated {sub}/')
  indices=[body.find('# '+s) for s in ORDER]
  if any(i<0 for i in indices) or indices!=sorted(indices):err(f'{skill.name}: PMCR-O section order missing or invalid')
 if not count:err('no usable skills detected')
 f=r/'mcp.json'
 if f.exists():
  try:
   c=obj(f)
   if not isinstance(c,dict) or set(c)!={'$schema','mcpServers'} or c.get('$schema')!='https://agent-plugins.org/schemas/1.0.0/mcp.schema.json' or not isinstance(c.get('mcpServers'),dict):err('mcp.json must use 1.0.0 schema and mcpServers map')
   else:
    for n,s in c['mcpServers'].items():
     if not isinstance(s,dict) or s.get('type') not in ('streamable-http','stdio','sse'):err(f'MCP {n}: unsupported type');continue
     if s['type']=='stdio' and not isinstance(s.get('command'),str):err(f'MCP {n}: missing command')
     if s['type']!='stdio' and not isinstance(s.get('url'),str):err(f'MCP {n}: missing url')
  except Exception as e:err(str(e))
 e=ext.get('org.pmcro',{})
 if isinstance(e,dict) and 'a2a' in e:
  rel=e['a2a']
  if not isinstance(rel,str) or not rel.startswith('./org.pmcro/') or '..' in Path(rel).parts:err('A2A extension path invalid')
  else:
   try:
    b=obj(r/rel)
    if b.get('format')!='pmcro-a2a-bindings/v1' or not isinstance(b.get('agents'),dict):err('A2A bindings invalid')
    else:
     for n,v in b['agents'].items():
      if not isinstance(v,dict) or not isinstance(v.get('agentCardUrl'),str) or not v['agentCardUrl'].startswith('https://'):err(f'A2A {n}: invalid card URL')
   except Exception as ex:err(str(ex))
 if errors:
  for x in errors:print('FAIL',x)
  print('RESULT FAIL:',len(errors),'errors');return 1
 print('PASS static package checks:',count,'skills; MCP handshake NOT_INVOKED; A2A invocation NOT_INVOKED');return 0
if __name__=='__main__':sys.exit(main())
