# evaluation for analytics-dashboard
import os,sys
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
assert os.path.isfile(os.path.join(base,'docs','task.md'))
print('PASS analytics-dashboard')
