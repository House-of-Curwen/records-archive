from pathlib import Path
import json, re, sys, yaml
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource
ROOT=Path(__file__).resolve().parents[1]
class Loader(yaml.SafeLoader): pass
# Preserve historical date strings; reject duplicate mapping keys.
Loader.yaml_implicit_resolvers={k:[(tag,rx) for tag,rx in v if tag!='tag:yaml.org,2002:timestamp'] for k,v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
def mapping(loader,node):
    result={}
    for k,v in node.value:
        key=loader.construct_object(k)
        if key in result: raise ValueError(f'Duplicate YAML key: {key}')
        result[key]=loader.construct_object(v)
    return result
Loader.add_constructor('tag:yaml.org,2002:map',mapping)
def read(path):
    m=re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)',path.read_text(encoding='utf-8'),re.S)
    if not m: raise ValueError('Missing YAML front matter')
    return yaml.load(m.group(1),Loader=Loader)
def main():
    schemas={str(p.relative_to(ROOT)):json.loads(p.read_text()) for p in (ROOT/'schemas').rglob('*.schema.json')}
    registry=Registry()
    for s in schemas.values():
        Draft202012Validator.check_schema(s); registry=registry.with_resource(s['$id'],Resource.from_contents(s))
    entries=json.loads((ROOT/'templates/template-register.json').read_text())['templates']; types={t['record_type']:t for t in entries}; errors=[]; records={}; refs=[]; assertion_refs=[]
    paths=[(ROOT/t['template_path'],t,True) for t in entries]+[(ROOT/'templates/universal-template.md',None,True)]
    paths += [(p,None,False) for p in (ROOT/'records').rglob('*.md') if p.name!='README.md']
    for p,t,template in paths:
        try:
            d=read(p)
            if not template: t=types[d['record']['type']]
            schema=schemas[t['schema_path'] if t else 'schemas/universal.schema.json']
            for e in Draft202012Validator(schema,registry=registry,format_checker=FormatChecker()).iter_errors(d): errors.append(f'{p.relative_to(ROOT)}: {e.json_path}: {e.message}')
            if template: continue
            rid=d['record']['id']; status=d['status']['record']
            if not rid or status=='draft': raise ValueError('Accepted records require assigned ID and non-draft status')
            if p.name!=rid+'.md' or p.parent!=ROOT/'records'/t['collection']: raise ValueError('Record path does not match identifier and collection')
            if rid in records: raise ValueError(f'Duplicate record identifier {rid}')
            records[rid]=d
            groups=[d[k] for k in ('sources','citations','assertions','relationships','discovered_sources')]+[d['research']['questions']]
            local=[x['id'] for g in groups for x in g]; citations={x['id'] for x in d['citations']}; sources={x['id'] for x in d['sources']}
            if len(local)!=len(set(local)): raise ValueError('Duplicate local identifier')
            for c in d['citations']:
                if c['source_id'] not in sources: raise ValueError('Unresolved citation source '+c['source_id'])
            if d['status']['acquisition'] in ('acquired','partially_acquired') and not any(x['acquisition_status'] in ('acquired','partially_acquired') for x in d['sources']): raise ValueError('Acquisition requires supporting acquired source')
            if d['status']['examination'] in ('preliminary','partial','complete') and not (d['research']['examination']['scope'] or '').strip(): raise ValueError('Examination requires scope')
            revision=d['website']['implemented_record_revision']
            if revision is not None and revision>d['record']['revision']: raise ValueError('Website revision exceeds record revision')
            for a in d['assertions']:
                if (a['verification_status']=='verified' or a['classification']=='verified_information') and not a['citation_ids']: raise ValueError('Verified assertion requires citation')
                for ref in a.get('conflicting_assertion_refs',[]): assertion_refs.append((rid,ref))
            def walk(x):
                if isinstance(x,dict):
                    for k,v in x.items():
                        if k=='citation_ids' and not set(v)<=citations: raise ValueError('Unresolved local citation')
                        if k in ('record_id','target_record_id') and v: refs.append((rid,v))
                        if k in ('related_record_ids','related_investigations'): refs.extend((rid,i) for i in v)
                        walk(v)
                elif isinstance(x,list):
                    for v in x: walk(v)
            walk(d)
        except Exception as e: errors.append(f'{p.relative_to(ROOT)}: {e}')
    for origin,target in refs:
        if target not in records: errors.append(f'{origin}: unresolved record reference {target}')
    for origin,ref in assertion_refs:
        target,sep,component=ref.partition('#')
        if not sep: target,component=origin,ref
        if target not in records or component not in {a['id'] for a in records[target]['assertions']}: errors.append(f'{origin}: unresolved assertion reference {ref}')
    if errors: print('\n'.join(errors),file=sys.stderr); return 1
    print(f'Validated {len(entries)} specialist templates, universal template and {len(records)} records'); return 0
if __name__=='__main__': sys.exit(main())
