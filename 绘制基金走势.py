import pathlib,json
p=pathlib.Path('基金组合_T0阈值监控台_优化Demo.html')
s=p.read_text(encoding='utf-8'); d=json.loads(pathlib.Path('基金T0净值记录.json').read_text(encoding='utf-8'))
colors=['#63d9d2','#ff7785','#ffce75','#8daaff','#c699ff']; dates=[x['date'] for x in d['history']]; parts=['<section><h2>相对 T0 净值走势</h2><svg viewBox="0 0 900 250" role="img" aria-label="净值标准化走势" style="width:100%">']
y=lambda v:20+(108-v)*10.5
for v in [90,95,100,103,105,108]:
 yy=y(v); parts.append(f'<path d="M55 {yy} H875" stroke="#354960" stroke-dasharray="4 4"/><text x="5" y="{yy+4}" fill="#a8b9cf" font-size="12">{v}</text>')
for i,date in enumerate(dates):
 x=60+i*800/max(1,len(dates)-1);parts.append(f'<text x="{x}" y="235" text-anchor="middle" fill="#a8b9cf" font-size="12">{date[5:]}</text>')
for j,(c,f) in enumerate(d['funds'].items()):
 pts=[]
 for i,h in enumerate(d['history']):
  if c not in h:
   if len(pts)>1: parts.append(f'<polyline points="{" ".join(pts)}" stroke="{colors[j]}" stroke-width="3" fill="none"/>')
   pts=[];continue
  x=60+i*800/max(1,len(dates)-1); yy=y(h[c]/f['t0']*100);pts.append(f'{x},{yy}');parts.append(f'<circle cx="{x}" cy="{yy}" r="4" fill="{colors[j]}"/>')
 if len(pts)>1: parts.append(f'<polyline points="{" ".join(pts)}" stroke="{colors[j]}" stroke-width="3" fill="none"/>')
parts.append('</svg><p>');parts.extend(f'<span style="color:{colors[j]}">● {c}　</span>' for j,c in enumerate(d['funds']));parts.append('</p><small>T0 = 100。缺失估值日留空。103 / 105 / 108 为反弹档，95 / 90 为风险线。</small></section>')
s=s.replace('<section><h2>阈值进度与建议</h2>',''.join(parts)+'<section><h2>阈值进度与建议</h2>');p.write_text(s,encoding='utf-8')

