import json
import pytest
from careerpilot.plans import fallback, parse_plan
@pytest.mark.parametrize('name,count',[('roadmap',8),('project',3)])
def test_complete(name,count):
 rows=fallback(name,'Data Scientist',['statistics']); assert len(parse_plan(name,json.dumps(rows)))==count
 with pytest.raises(ValueError): parse_plan(name,json.dumps(rows[:-1]))
