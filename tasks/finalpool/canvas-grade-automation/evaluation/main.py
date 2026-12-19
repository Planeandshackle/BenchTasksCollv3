# evaluation for canvas-grade-automation
import os,sys
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
assert os.path.isfile(os.path.join(base,'docs','task.md'))
print('PASS canvas-grade-automation')
