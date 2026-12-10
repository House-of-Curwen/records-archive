from pathlib import Path
import json,re,sys,argparse
from validate_records import read, main as validate
ROOT=Path(__file__).resolve().parents[1]
ID=re.compile(r'HOC-RA-(?!000000)[0-9]{6}$')
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def dump(p,d): p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def cell(v):
    if v is None: return ''
    if not isinstance(v,str): v=json.dumps(v,ensure_ascii=False)
    return v.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('|','\\|').replace('\n',' ')
def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); parser.add_argument('--validate-only',action='store_true'); args=parser.parse_args()
    if validate(): return 1
    idx=ROOT/'indexes'; allocation=load(idx/'identifier-allocation-register.json'); allocated={}
    for a in allocation['allocations']:
        rid=a['id']
        if not ID.fullmatch(rid) or rid in allocated or a['status'] not in ('reserved','assigned','retired'): raise ValueError('Invalid allocation: '+rid)
        allocated[rid]=a
    for rid,a in allocated.items():
        replacement=a.get('replacement_id')
        if replacement is not None and (a['status']!='retired' or replacement not in allocated or allocated[replacement]['status']=='reserved'): raise ValueError('Invalid replacement: '+rid)
        paths=a.get('previous_paths',[])
        if not isinstance(paths,list) or any(not isinstance(x,str) or not re.fullmatch(r'records/[a-z-]+/'+rid+r'\.md',x) for x in paths): raise ValueError('Invalid previous paths: '+rid)
        visited={rid}; target=replacement
        while target is not None:
            if target in visited or target not in allocated: raise ValueError('Invalid replacement chain: '+rid)
            visited.add(target); target=allocated[target].get('replacement_id')
    types={t['record_type']:t for t in load(ROOT/'templates/template-register.json')['templates']}
    locator=[]; sources=[]; seen=set()
    for p in sorted((ROOT/'records').rglob('*.md')):
        if p.name=='README.md': continue
        d=read(p); r=d['record']; s=d['status']; rid=r['id']; t=types[r['type']]; seen.add(rid)
        if rid not in allocated or allocated[rid]['status'] != ('retired' if s['record'] in ('superseded','withdrawn') else 'assigned'): raise ValueError('Allocation mismatch: '+rid)
        item={'id':rid,'title':r['title'],'record_type':r['type'],'collection':r['collection'],'path':p.relative_to(ROOT).as_posix(),'record_status':s['record']}; locator.append(item)
        if t['source_register_eligible'] and s['record']=='active' and s['acquisition'] in ('acquired','partially_acquired'):
            q=d['particulars']; sources.append({**item,'acquisition_status':s['acquisition'],'creator':q.get('author') or q.get('creator'),'edition':q.get('edition') or q.get('edition_or_version'),'date':q.get('publication_year') or q.get('publication_date') or q.get('creation_date'),'source_details':[{k:x.get(k) for k in ('title','creator','repository','collection','repository_reference','digital_url','acquired_form','acquisition_status')} for x in d['sources']], 'website_urls':d['website']['urls']})
    for rid,a in allocated.items():
        if a['status']=='assigned' and rid not in seen: raise ValueError('Assigned record missing: '+rid)
        if rid not in seen: locator.append({'id':rid,'record_status':a['status'],'path':None})
    for item in locator:
        a=allocated[item['id']]
        for key in ('replacement_id','previous_paths'):
            if key in a: item[key]=a[key]
    if args.validate_only:
        print('Allocation and replacement consistency passed'); return 0
    locator.sort(key=lambda x:x['id']); sources.sort(key=lambda x:x['id'])
    outputs={'record-locator.json':{'version':'1.0','records':locator},'master-source-register.json':{'version':'1.0','sources':sources}}
    lines=['# House of Curwen — Master Source Register','','Generated from accepted archive records. Do not edit manually.','','| ID | Title | Type | Acquisition | Creator | Edition | Date |','|---|---|---|---|---|---|---|']
    for s in sources: lines.append('| '+' | '.join([f"[{s['id']}](../{s['path']})",*[cell(s[k]) for k in ('title','record_type','acquisition_status','creator','edition','date')]])+' |')
    lines+=['',f'Total: {len(sources)} source records.','']
    contents={k:json.dumps(v,ensure_ascii=False,indent=2)+'\n' for k,v in outputs.items()}; contents['master-source-register.md']='\n'.join(lines)
    for name,value in contents.items():
        p=idx/name
        if args.check:
            if not p.exists() or p.read_text(encoding='utf-8')!=value: raise ValueError('Stale generated register: '+name)
        else: p.write_text(value,encoding='utf-8')
    from generate_indexes import generate
    generate(ROOT, args.check)
    print(f'{len(sources)} source records; {len(locator)} locator entries'); return 0
if __name__=='__main__': sys.exit(main())
