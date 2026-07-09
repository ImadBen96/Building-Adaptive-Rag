import os
import sys

fpath = os.path.join(os.path.dirname(__file__), 'chains')
sys.path.append(fpath)
print(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import answer_grader