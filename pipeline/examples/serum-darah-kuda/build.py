F=['_head.html','_alat.js','_props.js','_kandang.js','_orang.js','_ular.js','_makro.js','_lab.js','_rs.js','_shots.js','_tail.html']
open('scene.html','w').write('\n'.join(open(f).read() for f in F))
