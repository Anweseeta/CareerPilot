from careerpilot.tools import match,skills,ats,history,job_match

def test_match():
 assert match('Python and SQL',['python','sql','docker'])['score']==67
 assert match('python',[])['score'] is None
 assert not skills('pythonic')
def test_job():
 assert job_match('Python','Python and Docker')['score']==50

def test_ats():
 assert 0<=ats('education skills projects experience')['score']<=100

def test_history(tmp_path):
 p=tmp_path/'test.db'; history('save',{'a':1},p); rows=history('list',path=p); assert rows[0][2]=={'a':1}; history('delete',rows[0][0],p); assert not history('list',path=p)

def test_aliases_and_empty_job():
 assert job_match('Built agentic AI with Python','AI agents and Python')['score']==100
 assert job_match('Python','Friendly workplace')['score'] is None
