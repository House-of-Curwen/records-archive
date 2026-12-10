from pathlib import Path
import json
from validate_records import read
from generate_registers import cell
NAMES = ['record-catalogue','individual-index','family-index','surname-index','place-index','estate-index','subject-index','source-discovery-index','acquisition-index','examination-index','research-index','relationship-index','website-implementation-index','website-update-index']
def generate(root, check=False):
    indexes={n:[] for n in NAMES}
    for p in sorted((root/'records').rglob('*.md')):
        if p.name=='README.md': continue
        d=read(p); r=d['record']; s=d['status']; ref={'id':r['id'],'title':r['title'],'path':p.relative_to(root).as_posix(),'record_type':r['type']}
        def add(name, detail): indexes[name].append({**ref,'detail':detail})
        add('record-catalogue',s)
        if s['record']!='active': continue
        for category, entries in d['subjects'].items():
            for entry in entries:
                name={'individuals':'individual-index','families':'family-index','surnames':'surname-index','places':'place-index','estates':'estate-index'}.get(category,'subject-index')
                add(name,{'category':category,'reference':entry})
        for entry in d['discovered_sources']:
            add('source-discovery-index',entry)
            if entry['acquisition_status'] in ('not_assessed','identified','located','requested','partially_acquired','unavailable'):
                add('acquisition-index',{'kind':'discovered_source','discovered_source_id':entry['id'],'title':entry['title'],'status':entry['acquisition_status'],'record_id':entry.get('record_id')})
        if s['acquisition'] in ('not_assessed','identified','located','requested','partially_acquired','unavailable'): add('acquisition-index',{'kind':'record','status':s['acquisition']})
        if s['examination'] in ('not_started','preliminary','partial'): add('examination-index',{'status':s['examination'],'scope':d['research']['examination']})
        for entry in d['research']['questions']: add('research-index',{'kind':'question','entry':entry})
        for entry in d['research']['opportunities']: add('research-index',{'kind':'opportunity','entry':entry})
        if s['research'] in ('in_progress','pending_evidence'): add('research-index',{'kind':'record_status','status':s['research']})
        for entry in d['relationships']: add('relationship-index',entry)
        if s['website'] in ('pending','ready'): add('website-implementation-index',{'status':s['website'],'intended_collection':d['website']['intended_collection']})
        if s['website']=='update_required': add('website-update-index',{'status':s['website'],'urls':d['website']['urls']})
    for name, entries in indexes.items():
        entries.sort(key=lambda x:(x['id'],json.dumps(x['detail'],sort_keys=True,ensure_ascii=False)))
        title=name.replace('-',' ').title()
        lines=['# '+title,'','Generated from archive metadata. References are not verified identities or conclusions. Do not edit manually.','','| Record | Title | Recorded detail |','|---|---|---|']
        for e in entries: lines.append(f"| [{e['id']}](../{e['path']}) | {cell(e['title'])} | {cell(e['detail'])} |")
        lines+=['',f'Total: {len(entries)} entries.','']
        for ext, content in [('json',json.dumps({'version':'1.0','entries':entries},ensure_ascii=False,indent=2)+'\n'),('md','\n'.join(lines))]:
            path=root/'indexes'/f'{name}.{ext}'
            if check:
                if not path.exists() or path.read_text(encoding='utf-8')!=content: raise ValueError('Stale index: '+path.name)
            else: path.write_text(content,encoding='utf-8')
    print(f'Generated {len(indexes)} index pairs; {sum(map(len,indexes.values()))} entries')
