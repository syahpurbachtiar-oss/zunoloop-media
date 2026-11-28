import json
R=[
("Bau sampah jadi listrik, botol jadi pasir pantai… sampai kotoran gajah jadi kertas!","Bau sampah jadi listrik, botol jadi pasir pantai… sampai kotoran gajah jadi kertas!","SAMPAH JADI BERGUNA?!","*","sampah"),
("Di video ini kita bongkar delapan sampah yang ternyata berguna. Yang terakhir paling nggak masuk akal!","Di video ini kita bongkar delapan sampah yang ternyata berguna. Yang terakhir paling nggak masuk akal!","8 SAMPAH BERGUNA","*","delapan"),
("Nomor satu: bukit sampah raksasa di Amerika.","Nomor satu: bukit sampah raksasa di Amerika.","#1 SAMPAH → LISTRIK","*","Nomor satu"),
("Tebak dulu: listriknya cukup buat 4.000 rumah, atau 40.000 rumah?","Tebak dulu: listriknya cukup buat empat ribu rumah, atau empat puluh ribu rumah?","TEBAK DULU","*","Tebak"),
("Jawabannya: sekitar 40.000 rumah! Nomor dua: jalan raya dari plastik.","Jawabannya: sekitar empat puluh ribu rumah! Nomor dua: jalan raya dari plastik.","#2 PLASTIK → JALAN","*","Nomor dua"),
("Tebak: 1 km jalan menyerap berapa plastik? 10 kilo, atau 1 ton?","Tebak: satu kilometer jalan menyerap berapa plastik? Sepuluh kilo, atau satu ton?","TEBAK DULU","*","Tebak"),
("Benar, 1 ton! Nomor tiga: botol kaca yang pulang jadi pasir.","Benar, satu ton! Nomor tiga: botol kaca yang pulang jadi pasir.","#3 KACA → PASIR","*","Nomor tiga"),
("Tebak: mesinnya mengolah berapa kaca per jam? 30 kilo, atau 1,4 ton?","Tebak: mesinnya mengolah berapa kaca per jam? Tiga puluh kilo, atau satu koma empat ton?","TEBAK DULU","*","Tebak"),
("Jawabannya sekitar 1,4 ton per jam! Kalau sampai sini kamu kaget, subscribe dulu… masih ada lima lagi, makin aneh.","Jawabannya sekitar satu koma empat ton per jam! Kalau sampai sini kamu kaget, subscribe dulu… masih ada lima lagi, makin aneh.","MASIH ADA 5 LAGI","*","subscribe"),
("Nomor empat: ulat yang makan styrofoam. Tebak: 100 ulat sehari habis seberat apa? Satu pil, atau satu gelas?","Nomor empat: ulat yang makan styrofoam. Tebak: seratus ulat sehari habis seberat apa? Satu pil, atau satu gelas?","#4 STYROFOAM → ULAT","*","Nomor empat"),
("Cuma satu pil! Nomor lima: bus London yang jalan pakai ampas kopi.","Cuma satu pil! Nomor lima: bus London yang jalan pakai ampas kopi.","#5 AMPAS KOPI → BUS","*","Nomor lima"),
("Tebak: minyak kopi sebanyak 6.000 liter, cukup buat apa? Satu bus setahun, atau 100 bus sehari?","Tebak: minyak kopi sebanyak enam ribu liter, cukup buat apa? Satu bus setahun, atau seratus bus sehari?","TEBAK DULU","*","Tebak"),
("Jawabannya satu bus setahun! Nomor enam: rambut salon yang dikirim ke laut.","Jawabannya satu bus setahun! Nomor enam: rambut salon yang dikirim ke laut.","#6 RAMBUT → PAGAR MINYAK","*","Nomor enam"),
("Tebak: 1 gram rambut menahan berapa minyak? 0,8 gram, atau 8 kilo?","Tebak: satu gram rambut menahan berapa minyak? Nol koma delapan gram, atau delapan kilo?","TEBAK DULU","*","Tebak"),
("0,8 gram! Nomor tujuh: pembersih minyak yang nggak kelihatan.","Nol koma delapan gram! Nomor tujuh: pembersih minyak yang nggak kelihatan.","#7 BAKTERI ← MINYAK","*","Nomor tujuh"),
("Tebak: separuh minyaknya habis tiap berapa lama? 3 hari, atau 3 tahun?","Tebak: separuh minyaknya habis tiap berapa lama? Tiga hari, atau tiga tahun?","TEBAK DULU","*","Tebak"),
("Tiga hari! Dan nomor delapan, yang paling nggak masuk akal…","Tiga hari! Dan nomor delapan, yang paling nggak masuk akal…","#8 KOTORAN GAJAH → KERTAS","*","nomor delapan"),
("Tebak: 10 kilo kotoran gajah jadi berapa lembar kertas? 10, atau 100?","Tebak: sepuluh kilo kotoran gajah jadi berapa lembar kertas? Sepuluh, atau seratus?","TEBAK DULU","*","Tebak"),
("Seratus lembar! Delapan sampah, delapan cara jadi berguna.","Seratus lembar! Delapan sampah, delapan cara jadi berguna.","8 SAMPAH BERGUNA","*","berguna"),
("Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!","Selamat, kamu sekarang tahu rahasia yang nggak diketahui kebanyakan orang!","","*","Selamat"),
("Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!","Tonton video berikutnya di layar ini, dan subscribe biar nggak ketinggalan!","","*","subscribe"),
]
D={"slug":"long-sampah-hub","hook":"SAMPAH JADI BERGUNA?!","lines":[r[0] for r in R],"tts":[r[1] for r in R],"chips":[r[2] for r in R],"problems":["" for r in R],"stageKeys":[r[3] for r in R],"keys":[r[4] for r in R]}
st=[];t=.25;du=[]
for l in D["lines"]:
    x=round(.31*len(l.split())+.35,3);st.append(round(t,3));du.append(x);t+=x+.06
D["starts"]=st;D["durs"]=du;D["total"]=round(t+1.2,3)
json.dump(D,open("/home/claude/zl/long/hub/data.json","w"),ensure_ascii=False,indent=1)
print(len(R),D["total"])
