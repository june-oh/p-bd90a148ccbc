import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
for path in sys.argv[1:]:
    t = open(path, encoding='utf-8').read()
    try:
        d = json.loads(t)
    except Exception:
        i = t.find('{'); d = json.loads(t[i:])
    if isinstance(d, list): d = json.loads(d[0]['text'])
    p = d['property']
    print('##', p['gid'], p['name'], p['category'], d['location']['address'], p['shareWebLink'])
    for r in d['rooms']:
        rp = r['ratePlan']; at = [a['title'].split('\n')[0] for a in r['attributes']]
        canc = [a for a in at if '취소' in a]; ci = [a for a in at if a.startswith('체크인')]
        sup = rp['rateOptionId'].split(':-:')[1] if ':-:' in rp['rateOptionId'] else rp['rateOptionId']
        print(f"- {r['roomName']} | {rp['totalPrice']} | {sup} | {rp['status']} | {rp.get('discountType')}/{rp.get('priceLabel')} | {canc[0] if canc else '환불불가?'} | {ci[0] if ci else rp.get('checkInTime')} | {(r.get('urgentNotice') or {}).get('message','-')}")
