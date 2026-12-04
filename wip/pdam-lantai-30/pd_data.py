import json
R=[
("Siapa yang dorong air keran naik ke lantai 31?!","","","*","lantai 31"),
("Di apartemen Pakuwon Amor Bekasi yang tingginya 143 meter, tekanan pipa di jalan jelas nggak sampai ke atas.","","NGGAK SAMPAI","*","nggak sampai"),
("Jadi air ditampung dulu di tangki bawah, 69 meter kubik.","TANGKI BAWAH 69 m³","","*","tangki bawah"),
("Lalu pompa transfer mendorongnya naik, setara 176 meter.","POMPA TRANSFER","","*","pompa transfer"),
("Di atap, air disimpan di tangki 21 meter kubik.","TANGKI ATAP 21 m³","","*","tangki"),
("Dari sana air turun sendiri karena gravitasi, ke lantai 26 sampai paling bawah.","GRAVITASI","","*","gravitasi"),
("Tiap turun 10 meter, tekanannya naik sekitar 1 kilogram per sentimeter persegi.","10 m ≈ 1 kg/cm²","","*","10 meter"),
("Masalahnya, lantai paling atas terlalu dekat dengan tangki atap.","","TERLALU DEKAT","*","terlalu dekat"),
("Tekanannya kurang dari 1 kilogram, padahal keran butuh sekitar segitu.","","KURANG TEKANAN","*","kurang"),
("Makanya 6 lantai teratas dibantu pompa booster.","POMPA BOOSTER","","*","pompa booster"),
("Pompa ini menambah tekanan begitu ada keran yang dibuka.","TEKANAN DITAMBAH","","*","menambah tekanan"),
("Jadi air di lantai teratas didorong dua kali: naik ke atap, lalu dipompa lagi.","DIDORONG 2×","","*","dua kali"),
("Selamat, kamu udah tahu perjalanan air ke lantai teratas!","","","*","Selamat"),
("Follow, besok kita bongkar yang lain…","","","*","Follow"),
]
D={"slug":"pdam-lantai-30","hook":"SIAPA YANG DORONG?!","lines":[r[0] for r in R],"tts":[r[0] for r in R],"chips":[r[1] for r in R],"problems":[r[2] for r in R],"stageKeys":[r[3] for r in R],"keys":[r[4] for r in R]}
T={0:"Siapa yang dorong air keran naik ke lantai tiga puluh satu?!",1:"Di apartemen Pakuwon Amor Bekasi yang tingginya seratus empat puluh tiga meter, tekanan pipa di jalan jelas nggak sampai ke atas.",2:"Jadi air ditampung dulu di tangki bawah, enam puluh sembilan meter kubik.",3:"Lalu pompa transfer mendorongnya naik, setara seratus tujuh puluh enam meter.",4:"Di atap, air disimpan di tangki dua puluh satu meter kubik.",5:"Dari sana air turun sendiri karena gravitasi, ke lantai dua puluh enam sampai paling bawah.",6:"Tiap turun sepuluh meter, tekanannya naik sekitar satu kilogram per sentimeter persegi.",8:"Tekanannya kurang dari satu kilogram, padahal keran butuh sekitar segitu.",9:"Makanya enam lantai teratas dibantu pompa booster."}
for k,v in T.items(): D["tts"][k]=v
st=[];t=.25;du=[]
for l in D["lines"]:
    x=round(.33*len(l.split())+.4,3);st.append(round(t,3));du.append(x);t+=x+.06
D["starts"]=st;D["durs"]=du;D["total"]=round(t+1.2,3);D["_placeholder"]=True
json.dump(D,open("/home/claude/zl/pdam/data.json","w"),ensure_ascii=False,indent=1)
print(len(R),D["total"])
