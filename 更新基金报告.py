import json,pathlib,html
p=pathlib.Path('基金T0净值记录.json')
d=json.loads(p.read_text(encoding='utf-8-sig'))
names={'012643':'招商中证红利ETF联接A','003095':'中欧医疗健康混合A','161725':'招商中证白酒指数A','260108':'景顺长城新兴成长混合A','110011':'易方达优质精选混合(QDII)A'}
rows=[]
for c,f in d['funds'].items():
 r=(f['nav']/f['t0']-1)*100
 action='小仓观察' if c=='110011' else '按原计划观察，未触及阈值'
 if r<=-10: action='暂停等待，重新评估风险'
 elif r<=-5: action='风险预警，复核持仓'
 elif r>=3 and c!='110011': action='反弹档已触及，核对未执行批次'
 status=f.get('status','')
 rows.append(f'<tr><td>{names[c]}<br><small>{c}</small></td><td>{f["t0"]:.4f}</td><td>{f["nav"]:.4f}<br><small>{f.get("date","2026-12-18")} {status}</small></td><td class="{"up" if r>0 else "down"}">{r:+.2f}%</td><td>{action}</td><td><a href="{html.escape(f["source"])}">来源</a></td></tr>')
body='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>基金 T0 阈值监控台</title><style>body{background:#091321;color:#e7f1ff;font:15px/1.6 'Microsoft YaHei',sans-serif;margin:0}main{max-width:1300px;margin:auto;padding:30px}h1{font-size:36px;margin:5px 0}h2{font-size:20px}.muted,small{color:#9bafc7}section,article{background:#112034;border:1px solid #293c54;border-radius:15px;padding:18px;margin:15px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.grid article{margin:0}.up{color:#ff7785}.down{color:#57d3a0}.big{font-size:25px;font-weight:700}table{width:100%;border-collapse:collapse;min-width:700px}td,th{text-align:left;padding:12px;border-bottom:1px solid #293c54}th{color:#9bafc7}.scroll{overflow:auto}a{color:#7fe0d8}</style><main><small>基金组合 · 每日监控</small><h1>基金 T0 阈值监控台</h1><div class="muted">查询日 {d.get("checked","未记录")} · T0 为 2026-12-18 正式单位净值</div><div class="grid"><article>已建立基准<div class="big">5 / 5</div></article><article>反弹触发<div class="big">0</div></article><article>风险预警<div class="big">0</div></article><article>最终复核<div class="big">03/17</div></article></div><section><h2>阈值进度与建议</h2><div class="scroll"><table><thead><tr><th>基金</th><th>T0</th><th>最新净值 / 估值日</th><th>相对 T0</th><th>建议</th><th>数据</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table></div><p class="muted">反弹档 +3% / +5% / +8%。风险线 −5% / −10%。日期为各基金最近已确认净值日期；待核实数据会在对应行标注。实际成交需另行记录。</p></section><section><h2>复核日历</h2><p>2027-01-18 · 第一次复核</p><p>2027-02-17 · 第二次复核</p><p>2027-03-17 · 最终调整</p></section></main></html>'''
body=body.replace('查询日 {d.get("checked","未记录")}', '查询日 '+d.get('checked','未记录'))
pathlib.Path('基金组合_T0阈值监控台_优化Demo.html').write_text(body,encoding='utf-8')
