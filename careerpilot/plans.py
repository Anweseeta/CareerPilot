"""Complete structured plans with deterministic fallback and validation."""
import json

def fallback(name, target, missing):
    focus = ', '.join(missing[:3]) or 'advanced role-specific practice'
    if name == 'roadmap':
        tasks = [f'Study {focus}', 'Practise fundamentals on a small public dataset or sandbox', 'Build a role-specific prototype', 'Add validation and tests', 'Measure results against a baseline', 'Improve reliability and document limitations', 'Publish a reproducible portfolio demo', 'Practise explaining decisions and prepare applications']
        return [{'week': i, 'goal': task, 'deliverable': ['Study notes and exercises','Practice notebook','Working prototype','Test report','Evaluation report','Improved prototype and README','Portfolio repository','Interview notes'][i-1], 'resource': 'Official documentation and free tutorials for the selected tools'} for i,task in enumerate(tasks,1)]
    return [{'title': title, 'purpose': f'Practise {target} competencies: {focus}', 'stack': stack, 'milestones': steps} for title,stack,steps in [('Role-specific benchmark','Python and role-specific tools',['Choose a public task','Build a baseline','Evaluate and document']),('Skills demonstration dashboard','Python, Streamlit',['Define metrics','Build interactive views','Test and publish']),('Portfolio extension','Existing project stack',['Select an existing project','Add a missing competency','Document results and limitations'])]]

def parse_plan(name, content):
    text = content.strip()
    if text.startswith('```'):
        text = text.split('\n',1)[1].rsplit('```',1)[0].strip()
    rows = json.loads(text)
    count = 8 if name == 'roadmap' else 3
    if not isinstance(rows,list) or len(rows)!=count: raise ValueError('Incomplete plan')
    for i,row in enumerate(rows,1):
        fields = ('goal','deliverable','resource') if name=='roadmap' else ('title','purpose','stack')
        if not isinstance(row,dict) or any(not isinstance(row.get(k),str) or not row[k].strip() for k in fields): raise ValueError('Missing field')
        if name=='roadmap' and row.get('week')!=i: raise ValueError('Invalid week')
        if name=='project' and (not isinstance(row.get('milestones'),list) or len(row['milestones'])!=3 or any(not isinstance(x,str) or not x.strip() for x in row['milestones'])): raise ValueError('Invalid milestones')
    return rows
