import json
P=json.load(open('/home/claude/site_P.json'))
s=open('/home/claude/pat/src/page.html').read().replace('/*__P__*/',json.dumps(P,ensure_ascii=False,separators=(',',':')))
# the two pages are the same except for the line that tells Google each one's main address
for f,at in (('index.html',''),('shop.html','shop')): open('/home/claude/pat/site/'+f,'w').write(s.replace('<!--CANON-->','<link rel="canonical" href="https://saltydogzpatents.com/'+at+'">'))
print(len(s))
