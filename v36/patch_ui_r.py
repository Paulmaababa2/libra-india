R='/srv/libra/glpir-site/assets/rankings.js'; r=open(R,encoding='utf-8').read()
o1="""<th scope="col" class="num">${tr('Rank', 'रैंक')}</th></tr></thead>"""
assert o1 in r, 'rank th'
r=r.replace(o1,"""<th scope="col" class="num">${tr('Rank', 'रैंक')}</th><th scope="col" class="num">${tr('Engagement', 'सहभागिता')}</th><th scope="col">${tr('NIRF 2025 (institution)', 'NIRF 2025 (संस्थान)')}</th></tr></thead>""",1)
o2="""<span class="ir-rank${medal(l.rank)}">${l.rank}</span></td></tr>`"""
assert o2 in r
r=r.replace(o2,"""<span class="ir-rank${medal(l.rank)}">${l.rank}</span></td><td class="num"><a href="#/library/${l.key}?tab=engage">${fmt((l.engagement || {}).EOI)}</a></td><td class="tiny">${(l.nirf || []).length ? l.nirf.map(n => `${esc(n.list)} #${n.rank}`).join('<br>') : '<span class="muted">—</span>'}</td></tr>`""",1)
r=r.replace("""<td colspan="6">${tr('No library matches.'""","""<td colspan="8">${tr('No library matches.'""")
o3="""<a href="#/library/${l.key}?tab=pages">${tr('Pages read', 'पढ़े गए पृष्ठ')}</a></div>"""
assert o3 in r
r=r.replace(o3,"""<a href="#/library/${l.key}?tab=pages">${tr('Pages read', 'पढ़े गए पृष्ठ')}</a> · <a href="#/library/${l.key}?tab=engage">${tr('Engagement', 'सहभागिता')}</a></div>""",1)
open(R,'w',encoding='utf-8').write(r)
print('ok')
