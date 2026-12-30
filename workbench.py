#!/usr/bin/env python3
"""Offline creative-tool selector. Never installs, executes or connects upstream."""
import argparse
import json
import re
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
LOCK=ROOT/'sources.lock.json'
SHA=re.compile(r'[0-9a-f]{40}\Z')
SLUG=re.compile(r'[A-Za-z0-9_.-]+\Z')
ID=re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
CATS={'web','simulation','animation','interactive','reference','world'}
KINDS={'skill','skill-plus-kit','application','demo','reference-only','research-model'}
PROFILES={
 'landing-page':('motion-sites','walk-in','scroll-world'),
 'silent-animation':('claymation','papercraft','stickman-director','lemo-animi'),
 'benign-education':('teardown','factory-skill'),
 'interactive-study':('abyssal-garden','tailfin'),
 'world-research':('hy-world',),
}
GATES={
 'web':['One original hero scene and clear interaction brief.','Verify mobile, keyboard, reduced motion and no JS errors.','Observe actual scroll/interaction behavior and inspect asset provenance.'],
 'simulation':['Use synthetic benign inputs and state the model assumptions.','Cross-check numerical output with a known fixture.','Clearly label limitations: not engineering certification or safety data.'],
 'animation':['Use original characters and an explicitly silent preview.','Verify actual rendered frames, duration, loop continuity and visual quality.','Review tool permissions, sources and rights.'],
 'interactive':['Inspect existing demo as a reference, not a generator.','Measure frame pacing and rendering on target browser/device.','Review network and asset access before testing.'],
 'world':['Review exact model/component licenses, resource budget and hardware fit.','Require actual geometry/3DGS output inspection; no inference yet.','Use only synthetic/public or consented input after separate approval.'],
}

class ReviewError(ValueError): pass

def require(ok,msg):
    if not ok: raise ReviewError(msg)

def valid_path(s):
    return isinstance(s,str) and bool(s) and all(SLUG.fullmatch(p) and p not in ('.','..') for p in s.split('/'))

def validate(data):
    require(isinstance(data,dict) and data.get('schema')==1,'invalid schema')
    require(isinstance(data.get('reviewed_utc'),str) and data['reviewed_utc'].endswith('+00:00'),' UTC review timestamp required')
    rows=data.get('items');require(isinstance(rows,list) and len(rows)==13,'expected 13 sources')
    ids,repos=set(),set()
    for r in rows:
        require(isinstance(r,dict),'invalid row')
        for k in ('id','repo','url','branch','commit','readme','category','kind','license_review','summary_en','summary_ja','requirements_en','requirements_ja','review_en','review_ja'):
            require(isinstance(r.get(k),str) and r[k].strip() and not any(ord(c)<32 for c in r[k]),f'invalid {k}')
        require(ID.fullmatch(r['id']) and r['id'] not in ids,'bad/duplicate id')
        require(valid_path(r['repo']) and len(r['repo'].split('/'))==2 and r['repo'].lower() not in repos,'bad/duplicate repo')
        require(r['url']=='https://github.com/'+r['repo'] and SHA.fullmatch(r['commit']) and valid_path(r['readme']),'bad reference')
        require(r['category'] in CATS and r['kind'] in KINDS,'invalid category/kind')
        require((r['category']=='reference')==(r['kind']=='reference-only'),'inconsistent reference-only flag')
        require((r['id']=='claude-of-tanks')==(r['kind']=='reference-only'),'reference-only project not selectable')
        require(r.get('verification')=='metadata-readme-only' and type(r.get('archived')) is bool,'invalid verification state')
        rel=r.get('latest_stable_release')
        if rel is not None:
            require(isinstance(rel,dict) and isinstance(rel.get('tag_name'),str) and SLUG.fullmatch(rel['tag_name']),'invalid tag')
            require(rel.get('prerelease') is False and isinstance(rel.get('commit'),str) and SHA.fullmatch(rel['commit']) and valid_path(rel.get('readme')),'invalid release evidence')
            require(rel.get('html_url')==r['url']+'/releases/tag/'+rel['tag_name'],'invalid release link')
        ids.add(r['id']);repos.add(r['repo'].lower())
    require(all(id in ids for p in PROFILES.values() for id in p),'unknown profile id')
    return data

def load():
    return validate(json.loads(LOCK.read_text(encoding='utf-8')))

def source(r,stable=False):
    s=r.get('latest_stable_release') if stable else None
    return f"{r['url']}/blob/{(s or r)['commit']}/{(s or r)['readme']}"

def make_plan(data,profile):
    require(profile in PROFILES,'unknown profile')
    index={r['id']:r for r in data['items']}
    selected=[]
    for id in PROFILES[profile]:
        r=index[id];require(r['kind']!='reference-only','reference-only item')
        decision='hold' if r['archived'] or id in {'hy-world','lemo-animi'} else 'review-first'
        selected.append({'id':id,'kind':r['kind'],'documentation':source(r),'stable_documentation':source(r,True) if r.get('latest_stable_release') else None,
                         'decision':decision,'requirements':r['requirements_en'],'review':r['review_en'],'gates':GATES[r['category']],'executed':False})
    return {'mode':'planning-only','profile':profile,'candidates':selected,'note':'Candidates are alternatives, not a combined installer. No execution, inference, file upload, audio, payment or publishing.'}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('validate');ls=sub.add_parser('list');ls.add_argument('--category',choices=sorted(CATS));sh=sub.add_parser('show');sh.add_argument('id');pl=sub.add_parser('plan');pl.add_argument('--profile',choices=sorted(PROFILES),required=True)
    args=p.parse_args(argv)
    try:
        d=load()
        if args.cmd=='validate':print('PASS: 13 pinned source records; documentation only.');return 0
        if args.cmd=='list':
            out=[{'id':r['id'],'kind':r['kind'],'category':r['category'],'source':source(r),'stable_release':(r.get('latest_stable_release') or {}).get('tag_name')} for r in d['items'] if not args.category or args.category==r['category']]
        elif args.cmd=='show':
            r=next((r for r in d['items'] if r['id']==args.id),None);require(r is not None,'unknown source')
            if r['kind']=='reference-only':out={'id':r['id'],'kind':r['kind'],'reference_url':r['url']}
            else:out=dict(r,documentation_url=source(r))
        else:out=make_plan(d,args.profile)
        print(json.dumps(out,ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(f'Review error: {e}',file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
