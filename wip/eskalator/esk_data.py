import json
R=[
("Anak tangga eskalator ini… ke mana hilangnya di ujung atas?!","Anak tangga eskalator ini… ke mana hilangnya di ujung atas?!","","","*","hilangnya"),
("Ini eskalator stasiun MRT: miring tiga puluh derajat, jalan setengah meter per detik.","Ini eskalator stasiun Em Er Te: miring tiga puluh derajat, jalan setengah meter per detik.","30° · 0,5 m/s","","*","tiga puluh derajat"),
("Tiap anak tangga punya dua pasang roda, yang jalan di dua rel berbeda.","Tiap anak tangga punya dua pasang roda, yang jalan di dua rel berbeda.","2 PASANG RODA","","*","dua rel"),
("Roda depan disambung ke rantai yang menariknya; roda belakang cuma ikut relnya.","Roda depan disambung ke rantai yang menariknya; roda belakang cuma ikut relnya.","RANTAI + REL","","*","rantai"),
("Di bagian miring, dua rel itu beda tinggi, jadi tapaknya tetap datar dan membentuk undakan.","Di bagian miring, dua rel itu beda tinggi, jadi tapaknya tetap datar dan membentuk undakan.","UNDAKAN","","*","undakan"),
("Mendekati ujung, rel-relnya sejajar lagi… anak tangga merata jadi lantai datar.","Mendekati ujung, rel-relnya sejajar lagi… anak tangga merata jadi lantai datar.","JADI DATAR","","*","datar"),
("Lalu ia menyelinap di bawah pelat sisir, yang giginya pas masuk ke alur anak tangga.","Lalu ia menyelinap di bawah pelat sisir, yang giginya pas masuk ke alur anak tangga.","PELAT SISIR","","*","pelat sisir"),
("Di bawah lantai, rantainya melingkari roda gigi yang diputar motor.","Di bawah lantai, rantainya melingkari roda gigi yang diputar motor.","MOTOR + RODA GIGI","","*","motor"),
("Anak tangganya ikut berputar, lalu balik ke bawah dalam posisi terbalik.","Anak tangganya ikut berputar, lalu balik ke bawah dalam posisi terbalik.","BALIK TERBALIK","","*","terbalik"),
("Di ujung bawah ia berputar lagi, dan muncul jadi anak tangga yang sama.","Di ujung bawah ia berputar lagi, dan muncul jadi anak tangga yang sama.","PUTARAN TANPA UJUNG","","*","sama"),
("Pegangan tangannya juga karet yang melingkar, digerakkan mesin yang sama, sama cepatnya.","Pegangan tangannya juga karet yang melingkar, digerakkan mesin yang sama, sama cepatnya.","PEGANGAN IKUT BERPUTAR","","*","pegangan"),
("Pelat sisir punya sakelar: kalau ada benda yang menekannya, eskalator langsung berhenti.","Pelat sisir punya sakelar: kalau ada benda yang menekannya, eskalator langsung berhenti.","SAKELAR PENGAMAN","","*","berhenti"),
("Tetap saja: berdiri di dalam garis kuning, dan jauhkan tali sepatu dari pinggir!","Tetap saja: berdiri di dalam garis kuning, dan jauhkan tali sepatu dari pinggir!","GARIS KUNING","","*","garis kuning"),
("Selamat, kamu udah tahu ke mana anak tangga eskalator menghilang!","Selamat, kamu udah tahu ke mana anak tangga eskalator menghilang!","","","*","Selamat"),
("Follow, besok kita bongkar yang lain…","Follow, besok kita bongkar yang lain…","","","*","Follow"),
]
D={"slug":"eskalator","hook":"KE MANA HILANGNYA?!","lines":[r[0] for r in R],"tts":[r[1] for r in R],"chips":[r[2] for r in R],"problems":[r[3] for r in R],"stageKeys":[r[4] for r in R],"keys":[r[5] for r in R]}
st=[];t=.25;du=[]
for l in D["lines"]:
    x=round(.31*len(l.split())+.35,3);st.append(round(t,3));du.append(x);t+=x+.06
D["starts"]=st;D["durs"]=du;D["total"]=round(t+1.2,3)
json.dump(D,open("/home/claude/zl/esk/data.json","w"),ensure_ascii=False,indent=1)
print(len(R),D["total"],sum(len(l.split()) for l in D["lines"]))
