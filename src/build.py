import json
P=json.load(open('/home/claude/site_P.json'))
s=open('/home/claude/pat/src/page.html').read().replace('/*__P__*/',json.dumps(P,ensure_ascii=False,separators=(',',':')))
for f in ('index.html','shop.html'): open('/home/claude/pat/site/'+f,'w').write(s)
print(len(s))
