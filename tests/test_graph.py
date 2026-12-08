from careerpilot.graph import build_graph

def test_demo():
 result=build_graph().invoke({'resume':'Python SQL','target':'Data Scientist','mode':'analysis','outputs':{},'logs':[]},config={'recursion_limit':40})
 assert 'review' in result['outputs'] and 'roadmap' in result['outputs']
 assert result['next']=='end'
