#!/usr/bin/env python3
"""Configure a supplied remote MCP endpoint. Does NOT prove an MCP handshake."""
import argparse,json,re
from pathlib import Path
from urllib.parse import urlsplit
NAME=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
def main():
 p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('--name',required=True);p.add_argument('--url',required=True);p.add_argument('--replace',action='store_true');a=p.parse_args()
 if not NAME.fullmatch(a.name):p.error('server name must be lowercase kebab-case')
 u=urlsplit(a.url)
 if u.scheme!='https' or not u.hostname or u.username or u.password or u.fragment:p.error('verified HTTPS URL required; credentials/fragments prohibited')
 root=Path(a.root);f=root/'mcp.json'
 if not (root/'plugin.json').is_file():p.error('plugin.json is missing')
 if not f.is_file():p.error('mcp.json is missing')
 doc=json.loads(f.read_text(encoding='utf-8'))
 if doc.get('$schema')!='https://agent-plugins.org/schemas/1.0.0/mcp.schema.json' or not isinstance(doc.get('mcpServers'),dict):p.error('mcp.json is not a valid Agent Plugins 1.0 container')
 if a.name in doc['mcpServers'] and not a.replace:p.error('server exists; use --replace if authorized')
 doc['mcpServers'][a.name]={'type':'streamable-http','url':a.url}
 f.write_text(json.dumps(doc,indent=2)+'\n',encoding='utf-8')
 print('CONFIGURED',a.name,'(MCP handshake NOT_INVOKED)')
if __name__=='__main__':main()
