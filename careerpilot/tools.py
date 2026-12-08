import re, sqlite3, json
from pathlib import Path
ROLES={
 'Generative AI Engineer':['python','llm','rag','langchain','langgraph','fastapi','docker','evaluation'],
 'Machine Learning Engineer':['python','scikit-learn','pytorch','statistics','sql','docker','mlops'],
 'Data Scientist':['python','sql','statistics','pandas','numpy','scikit-learn','visualization'],
 'Cloud Engineer':['linux','aws','azure','docker','kubernetes','terraform','networking','ci/cd'],
 'Software Engineer':['python','java','git','sql','algorithms','testing','rest api'],
 'Quant Research Intern':['python','statistics','probability','linear algebra','calculus','time series','numpy']}
ROLES['Data Scientist'] += ['probability','hypothesis testing','regression','model evaluation','feature engineering','data cleaning','experimental design']
ROLES['Data Analyst']=['python','sql','excel','power bi','statistics','visualization','pandas']
EXTRA_SKILLS=['git','github','api','machine learning','deep learning','nlp','ai agents','prompt engineering','streamlit','flask','javascript','typescript','react','html','css','postgresql','mongodb','redis','gcp','pytorch','tensorflow','hugging face','transformers','communication','testing','agile','excel','tableau','power bi','rest api','generative ai','python','sql']
ALIASES={'llm':['large language models','llms','large language model'],'ai agents':['agentic ai','multi-agent systems','ai agent'],'generative ai':['genai','gen ai'],'machine learning':['ml'],'nlp':['natural language processing'],'aws':['amazon web services'],'azure':['microsoft azure'],'gcp':['google cloud platform'],'rag':['retrieval augmented generation','retrieval-augmented generation'],'scikit-learn':['sklearn'],'visualization':['plotly','matplotlib'],'ci/cd':['github actions'],'rest api':['restful api'],'evaluation':['model evaluation']}
ALIASES.update({'model evaluation':['model training & evaluation','cross-validation','roc-auc'],'data cleaning':['text cleaning','data preprocessing'],'regression':['linear regression','logistic regression'],'statistics':['statistical analysis','statistical inference']})
def contains(text, term):
 return any(re.search(r'(?<!\w)'+re.escape(x)+r'(?!\w)',text,re.I) for x in [term]+ALIASES.get(term,[]))
def skills(text):
 return sorted(x for x in set(sum(ROLES.values(),[])+EXTRA_SKILLS) if contains(text,x))
def match(text, required):
 required=list(dict.fromkeys(required)); found=[x for x in required if contains(text,x)]; missing=[x for x in required if x not in found]
 return {'score':round(100*len(found)/len(required)) if required else None,'matched':found,'missing':missing}
def rankings(text):
 return sorted([{'role':r,**match(text,s)} for r,s in ROLES.items()],key=lambda x:x['score'],reverse=True)
def ats(text):
 sections={x:contains(text,x) for x in ['education','skills','projects','experience']}; email=bool(re.search(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',text)); words=len(text.split())
 actions=bool(re.search(r"\b(built|developed|implemented|designed|created|improved|deployed|trained|tested|led|analysed|analyzed)\b",text,re.I))
 metrics=bool(re.search(r"\d+(?:\.\d+)?\s*(?:%|percent|users|seconds|records|samples)",text,re.I))
 suggestions=[f"Add a clear {k} section if applicable." for k,v in sections.items() if not v]
 if not actions: suggestions.append("Use specific action verbs to describe actual work.")
 if not metrics: suggestions.append("Add verified measurable outcomes where available; never invent metrics.")
 if not email: suggestions.append("Include a professional contact email.")
 if not 100<=words<=1000: suggestions.append("Review resume length for relevance.")
 return {'score':sum(sections.values())*10+15*email+15*(100<=words<=1000)+15*actions+15*metrics,'sections':sections,'email_detected':email,'words':words,'suggestions':suggestions,'note':'Heuristic text checklist, not a commercial ATS or layout assessment.'}

def job_match(text,jd):
 return match(text,skills(jd))
DB=Path(__file__).resolve().parent.parent/'history.db'
def history(action, payload=None, path=DB):
 with sqlite3.connect(path) as db:
  db.execute('CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, data TEXT)')
  if action=='save': db.execute('INSERT INTO reports(data) VALUES (?)',(json.dumps(payload),))
  elif action=='delete': db.execute('DELETE FROM reports WHERE id=?',(payload,))
  elif action=='clear': db.execute('DELETE FROM reports')
  elif action=='list': return [(i,t,json.loads(d)) for i,t,d in db.execute('SELECT id,created,data FROM reports ORDER BY id DESC')]
