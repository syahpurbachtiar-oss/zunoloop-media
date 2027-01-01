import os
F=['_head.html','_alat.js','_ruang.js','_makro.js','_shots.js','_tail.html']
open('scene.html','w').write('\n'.join(open(f).read() for f in F if os.path.exists(f)))
