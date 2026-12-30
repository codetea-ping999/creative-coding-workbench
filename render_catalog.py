"""Generate bilingual catalog tables from reviewed sources, offline."""
import argparse
from workbench import ROOT, load, source

def render(lang):
    data=load(); ja=lang=='ja'
    lines=['# 固定ソース13件' if ja else '# 13 reviewed sources','',data['reviewed_utc'],'',
           '安定版なし＝確認時 GitHub Latest Release がないという意味。上流実行未検証。' if ja else 'No stable release means no GitHub Latest Release observed at snapshot. No upstream execution verified.','',
           '| Source & fixed README | Type | Stable release | License review | Purpose / requirements / limits |','|---|---|---|---|---|']
    esc=lambda x:x.replace('|','\\|').replace('\n',' ')
    for r in data['items']:
        s=r.get('latest_stable_release')
        tag=f"[{s['tag_name']}]({s['html_url']}) / [README]({source(r,True)})" if s else '—'
        doc=f"[{r['repo']}]({r['url'] if r['kind']=='reference-only' else source(r)})"
        cells=[doc,r['kind'],tag,r['license_review'],r['summary_'+lang]+' '+r['requirements_'+lang]+' '+r['review_'+lang]]
        lines.append('| '+' | '.join(esc(x) for x in cells)+' |')
    return '\n'.join(lines)+'\n'
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    for lang in ('en','ja'):
        path=ROOT/'docs'/f'CATALOG.{lang}.md';content=render(lang)
        if a.check:
            if path.read_text(encoding='utf-8')!=content:print('Catalog drift',path.name);return 1
        else:path.write_text(content,encoding='utf-8')
    print('Catalog current');return 0
if __name__=='__main__':raise SystemExit(main())
