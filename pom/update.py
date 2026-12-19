import json
R='/root/.claude/projects/-home-claude-pom-media/863d852e-a471-51e5-95b5-89e977639a35/tool-results/'
P='2026-12-19'
eps=json.load(open('performance.json'))
ig=json.load(open(R+'toolu_012eCcnK3KWZg88KcRCefNCv.txt'))['rows']
yt=json.load(open(R+'toolu_01RcBZ7NRYaHfQe5MSdGPX9w.txt'))['rows']
f=lambda x: None if x is None else float(x)
igmap={r[0][:8]:r for r in ig}
ytmap={r[1]:r for r in yt}
used_ig=set(); used_yt=set()
for e in eps:
    if e.get('removed'): continue
    pu=e.get('posted_utc',{})
    d=(pu.get('instagram') or e['published'])[:10].replace('-','')
    if e.get('platforms')==['tiktok']: continue
    r=igmap.get(d)
    if r:
        used_ig.add(d)
        awt=f(r[10]); dur=e['duration']
        old=e.get('instagram',{})
        e['instagram']={'reach':int(f(r[2])),'views':int(f(r[3])),'likes':int(f(r[4])),'comments':int(f(r[5])),
          'shares':int(f(r[6])),'saved':int(f(r[7])),'retention':round(awt/dur*100,1),'reelsViewRate':round(f(r[9]),1),
          'avgWatchTime':awt,'retention_source':'derived avgWatchTime/duration (Metricool IGRE27 returned null)','pulled':P}
        e.setdefault('posted_utc',{})['instagram']=f"{r[0][:4]}-{r[0][4:6]}-{r[0][6:8]}T{r[0][8:10]}:{r[0][10:12]}"
    t=e.get('youtube_title') or e.get('platform_ids',{}).get('youtube_title')
    r=ytmap.get(t)
    if r:
        used_yt.add(t)
        v=int(f(r[2]))
        y={'views':v,'averageViewDuration':int(f(r[3])),'likes':int(f(r[4])),'comments':int(f(r[5])),'shares':int(f(r[6])),'pulled':P}
        if v<100: y['note']=f"only {v} views (Metricool {P}) - YouTube barely distributed it; check in YouTube Studio"
        e['youtube']=y
        e.setdefault('posted_utc',{})['youtube']=f"{r[0][:4]}-{r[0][4:6]}-{r[0][6:8]}T{r[0][8:10]}:{r[0][10:12]}"
        if 'youtube_note' in e and e['id']!='ep035_december_yes_list': del e['youtube_note']
    elif e['id']=='ep035_december_yes_list':
        e['youtube_note']="still not in Metricool 'videos published in range' on 2026-12-19 (pulled Nov 1-Dec 19; Dec 4 and Dec 6 uploads are) - check in YouTube Studio whether the Dec 5 Short went out"
print('unmatched IG', [k for k in igmap if k not in used_ig])
print('unmatched YT', [k for k in ytmap if k not in used_yt])
json.dump(eps,open('performance.json','w'),indent=1,ensure_ascii=False)
