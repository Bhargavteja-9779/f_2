#!/usr/bin/env python3
import sys,re,html
t=open(sys.argv[1],encoding="utf-8",errors="replace").read()
t=re.sub(r'<(script|style|svg|noscript).*?</\1>','',t,flags=re.S)
t=re.sub(r'<(br|/p|/h[1-6]|/li|/tr|/div)[^>]*>','\n',t)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
