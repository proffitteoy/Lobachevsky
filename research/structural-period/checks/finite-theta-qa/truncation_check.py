"""Same precision, wider cutoffs; independent of the precision ladder."""
import json,time
from pathlib import Path
from qa import run
start=time.time();r=run(340,280,26);r['seconds']=time.time()-start
Path(__file__).with_name('truncation_check.json').write_text(json.dumps(r,indent=2))
print(json.dumps(r),flush=True)
