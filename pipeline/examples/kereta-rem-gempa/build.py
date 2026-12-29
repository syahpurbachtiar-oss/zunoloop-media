import os
F=['_head.html','_alat.js','_kereta.js','_jalur.js','_set2.js','_orang.js','_set3.js','_shots.js','_tail.html']
open('scene.html','w').write('\n'.join(open(f).read() for f in F if os.path.exists(f)))
