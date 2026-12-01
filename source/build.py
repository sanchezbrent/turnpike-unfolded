from pathlib import Path
import shutil, subprocess, sys
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'source/build_data.py')],check=True)
for name in ['index.html','styles.css','app.js']:
 shutil.copyfile(root/'source'/name,root/'dist'/name)
print('Built dist/')
