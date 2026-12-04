import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
if isinstance(d,list): d=json.loads(d[0]['text'])
p=d['property'];print(p['gid'],p['name'],p['category'],d['location']['address']);print(p['shareWebLink'])
for r in d.get('rooms',[]):
    rp=r['ratePlan'];at=[a['title'] for a in r['attributes']]
    c=[a for a in at if '취소' in a];ci=[a for a in at if a.startswith('체크인')]
    sup=re.search(r'GDS:-:(\w+)',rp['rateOptionId']).group(1)
    u=(r.get('urgentNotice') or {}).get('message','-')
    print(f"{rp['totalPrice']}|{r['roomName']}|{sup}|{c[0] if c else '취소불가'}|{ci[0] if ci else rp.get('checkInTime')}|{u}|{rp.get('discountType')}|{rp['status']}")
