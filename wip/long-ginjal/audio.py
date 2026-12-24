"""Rakit narasi video panjang: jeda alami antar kalimat + celah khusus (logo). python3 audio.py DIR SUMBER n GAPS.json"""
import json,subprocess,sys,os,re
sys.path.insert(0,'/home/claude/zunoloop-media/pipeline'); import vo_norm
D,SRC,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); G=json.loads(sys.argv[4]); LEAD,GAP,TAIL=G.get('lead',.35),G.get('gap',.28),G.get('tail',1.4)
run=lambda *a:subprocess.run(a,check=True)
dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
s=json.load(open(f'{SRC}/data.json')); st=[];du=[];ph=[];t=LEAD
for i in range(1,n+1):
    run('ffmpeg','-v','error','-y','-i',f'{SRC}/mp3/{i:02d}.mp3','-af','silenceremove=start_periods=1:start_silence=0.03:start_threshold=-50dB:detection=peak,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-50dB:detection=peak,areverse','-ar','44100','-ac','1',f'{D}/trim/{i:02d}.wav')
    vo_norm.norm(f'{D}/trim/{i:02d}.wav',f'{D}/sp/{i:02d}.wav')
    d=dur(f'{D}/sp/{i:02d}.wav'); o=subprocess.run(['ffmpeg','-hide_banner','-i',f'{D}/sp/{i:02d}.wav','-af','silencedetect=noise=-36dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    st.append(round(t,3)); du.append(round(d,3)); ph.append([round(t+float(x),2) for x in re.findall(r'silence_end: ([\d.]+)',o)]); t+=d+G.get('after',{}).get(str(i),GAP)
total=round(st[-1]+du[-1]+TAIL,3)
f=[];
for i in range(n): f+=['-i',f'{D}/sp/{i+1:02d}.wav']
fc=''.join(f'[{i}]adelay={int(st[i]*1000)}:all=1[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,apad,atrim=0:{total}[o]'
run('ffmpeg','-v','error','-y',*f,'-filter_complex',fc,'-map','[o]','-ar','44100','-ac','1',f'{D}/vo.wav')
json.dump({'lines':s['lines'][:n],'starts':st,'durs':du,'total':total,'ph':ph},open(f'{D}/data.json','w'),ensure_ascii=False,indent=1)
for i in range(n): print(i+1,st[i],round(st[i]+du[i],2),ph[i],s['lines'][i][:60])
print('total',total)
