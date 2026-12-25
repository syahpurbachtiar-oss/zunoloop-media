import json,re
S='/home/claude/zl/miskin-long'
AF={'A5':4.8,'A13':6.7,'B6':6.7,'B12':6.7,'C6':6.7,'C14':6.9,'D4':.9,'D10':1.0,'E6':1.0}
n=lambda w:len(re.sub(r'[^\w]','',w))+1
t=.35;T={}
for g in 'ABCDE':
    for i,l in enumerate(json.load(open(f'{S}/{g}/data.json'))['lines'],1):
        k=f'{g}{i}';w=[];s=t
        for x in l.split():
            w.append([x,round(t,2)]);t+=n(x)*.0625+(.28 if re.search(r'[.?!:…]$',x) else .12 if x[-1]==',' else 0)
        T[k]={'t':round(s,3),'e':round(t-.25,3),'ph':[],'l':l,'w':w};t+=AF.get(k,.28)-.25
end=T['E11']['e'];json.dump({'T':T,'total':round(end+11.4,3),'starts':[],'durs':[],'lines':['x']},open('data.json','w'),ensure_ascii=False)
print(end)
