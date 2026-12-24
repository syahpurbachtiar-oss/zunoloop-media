import json,subprocess,os,re,sys
sys.path.insert(0,'/home/claude/zunoloop-media/pipeline'); import vo_norm
S='/home/claude/zl/ginjal-long'
run=lambda *a:subprocess.run(a,check=True)
dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
AF={'A4':.45,'A5':4.6,'A15':7.4,'B8':8.2,'C6':7.6,'C15':8.2,'D6':7.8,'D11':3.0,'E7':1.8,'E15':2.0}
o=json.load(open(f'{S}/open/data.json')); t=.35; T={}
for g in 'ABCDEF':
    d=json.load(open(f'{S}/{g}/data.json'))
    for i,l in enumerate(d['lines'],1):
        k=f'{g}{i}'; tr=f'trim/{k}.wav'; sp=f'sp/{k}.wav'
        run('ffmpeg','-v','error','-y','-i',f'{S}/{g}/mp3/{i:02d}.mp3','-af','silenceremove=start_periods=1:start_silence=0.03:start_threshold=-50dB:detection=peak,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-50dB:detection=peak,areverse','-ar','44100','-ac','1',tr); vo_norm.norm(tr,sp)
        D=dur(sp); e=subprocess.run(['ffmpeg','-hide_banner','-i',sp,'-af','silencedetect=noise=-36dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
        T[k]={'t':round(t,3),'e':round(t+D,3),'ph':[round(t+float(x),2) for x in re.findall(r'silence_end: ([\d.]+)',e)][:-1],'l':l}; t+=D+AF.get(k,.28)
end=T['F5']['e']; total=round(end+4.6+7.0,3)
assert abs(T['A7']['t']-o['starts'][6])<.02,(T['A7']['t'],o['starts'][6])
json.dump({'T':T,'total':total,'starts':[],'durs':[],'lines':['x']},open('data.json','w'),ensure_ascii=False,indent=1)
n=len(T); ks=list(T); inp=sum([['-i',f'sp/{k}.wav'] for k in ks],[])
fc=''.join(f'[{i}]adelay={int(T[k]["t"]*1000)}:all=1[a{i}];' for i,k in enumerate(ks))+''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,apad,atrim=0:{total}[o]'
run('ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-ar','44100','-ac','1','vo.wav')
for k in ks: print(k,T[k]['t'],T[k]['e'],T[k]['ph'],T[k]['l'])
print('total',total,total/60)
