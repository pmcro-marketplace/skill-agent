#!/usr/bin/env python3
"""Fetch/validate A2A v1 Agent Card and write a PMCR-O extension. No A2A task is sent."""
import argparse,json,re,ssl
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request,urlopen
NAME=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
def url_ok(value):
 try:
  v=urlsplit(value);return v.scheme=='https' and bool(v.hostname) and not v.username and not v.password and not v.fragment
 except ValueError:return False
def main():
 p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('--name',required=True);p.add_argument('--card-url',required=True);p.add_argument('--replace',action='store_true');a=p.parse_args()
 if not NAME.fullmatch(a.name):p.error('agent key must be lowercase kebab-case')
 if not url_ok(a.card_url):p.error('HTTPS Agent Card URL without embedded credentials is required')
 root=Path(a.root);mf=root/'plugin.json'
 if not mf.is_file():p.error('plugin.json missing')
 manifest=json.loads(mf.read_text(encoding='utf-8'))
 if manifest.get('$schema')!='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':p.error('not a 1.0.0 plugin')
 binding=root/'org.pmcro/a2a.json';doc=json.loads(binding.read_text(encoding='utf-8')) if binding.exists() else {'format':'pmcro-a2a-bindings/v1','agents':{}}
 if doc.get('format')!='pmcro-a2a-bindings/v1' or not isinstance(doc.get('agents'),dict):p.error('invalid PMCR-O binding file')
 if a.name in doc['agents'] and not a.replace:p.error('agent exists; use --replace if authorized')
 try:
  # Limit response size; do not follow redirects to non-HTTPS destinations.
  with urlopen(Request(a.card_url,headers={'Accept':'application/json','User-Agent':'pmcro-agent-skills/1.0'}),timeout=10,context=ssl.create_default_context()) as response:
   if not url_ok(response.geturl()):raise ValueError('Agent Card redirected to a non-HTTPS URL')
   raw=response.read(1024*1024+1)
   if len(raw)>1024*1024:raise ValueError('Agent Card exceeds 1 MiB')
  card=json.loads(raw)
 except Exception as exc:p.error(f'Agent Card discovery failed: {exc}')
 if not isinstance(card,dict):p.error('Agent Card must be an object')
 for field in ('name','description','version'):
  if not isinstance(card.get(field),str) or not card[field].strip():p.error(f'Agent Card missing {field}')
 interfaces=card.get('supportedInterfaces');skills=card.get('skills')
 if not isinstance(interfaces,list) or not interfaces:p.error('Agent Card lacks supportedInterfaces')
 if not isinstance(skills,list) or not skills:p.error('Agent Card lacks skills')
 for i in interfaces:
  if not isinstance(i,dict) or not url_ok(i.get('url','')) or not isinstance(i.get('protocolBinding'),str) or not isinstance(i.get('protocolVersion'),str):p.error('invalid supportedInterfaces entry')
 for s in skills:
  if not isinstance(s,dict) or any(not isinstance(s.get(k),str) or not s[k] for k in ('id','name','description')) or not isinstance(s.get('tags'),list):p.error('invalid skill metadata')
 if not isinstance(card.get('capabilities'),dict) or not isinstance(card.get('defaultInputModes'),list) or not isinstance(card.get('defaultOutputModes'),list):p.error('Agent Card lacks capabilities or I/O modes')
 doc['agents'][a.name]={'agentCardUrl':a.card_url,'name':card['name'],'version':card['version'],'supportedInterfaces':interfaces,'skillIds':[s['id'] for s in skills]}
 manifest.setdefault('extensions',{}).setdefault('org.pmcro',{})['a2a']='./org.pmcro/a2a.json'
 binding.parent.mkdir(parents=True,exist_ok=True)
 binding.write_text(json.dumps(doc,indent=2)+'\n',encoding='utf-8');mf.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
 print('DISCOVERED',card['name'],'interfaces:',len(interfaces),'skills:',len(skills));print('CONFIGURED',a.name,'(A2A task NOT_INVOKED)')
if __name__=='__main__':main()
