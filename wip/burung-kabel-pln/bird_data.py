import json
R=[
("Kabel ini dua puluh ribu volt… kok burungnya nggak kesetrum?!","Kabel ini dua puluh ribu volt… kok burungnya nggak kesetrum?!","","","*","nggak kesetrum"),
("Ini jaringan SUTM PLN, listrik tegangan menengah yang lewat di atas jalan kita.","Ini jaringan Es U Te Em Pe El En, listrik tegangan menengah yang lewat di atas jalan kita.","SUTM 20 kV","","*","tegangan menengah"),
("Kawatnya aluminium telanjang, tanpa pembungkus, dipasang di atas isolator.","Kawatnya aluminium telanjang, tanpa pembungkus, dipasang di atas isolator.","KAWAT TELANJANG","","*","telanjang"),
("Kuncinya: listrik cuma mengalir kalau ada beda tegangan.","Kuncinya: listrik cuma mengalir kalau ada beda tegangan.","BUTUH BEDA TEGANGAN","","*","beda tegangan"),
("Kedua kaki burung berdiri di kawat yang sama, jadi tegangannya hampir sama persis.","Kedua kaki burung berdiri di kawat yang sama, jadi tegangannya hampir sama persis.","TEGANGAN SAMA","","*","sama"),
("Bedanya cuma sekitar seperseratus volt… terlalu kecil buat terasa.","Bedanya cuma sekitar seperseratus volt… terlalu kecil buat terasa.","BEDA ±0,01 V","","*","seperseratus"),
("Jadi arus tetap lewat kawat aluminium, nggak belok lewat tubuh burung.","Jadi arus tetap lewat kawat aluminium, nggak belok lewat tubuh burung.","ARUS TETAP DI KAWAT","","*","kawat"),
("Burung nggak kebal listrik. Bahaya muncul kalau ia menyentuh dua kawat sekaligus…","Burung nggak kebal listrik. Bahaya muncul kalau ia menyentuh dua kawat sekaligus…","2 KAWAT = BAHAYA","","*","dua kawat"),
("…atau menyentuh kawat sambil menyentuh tiang yang tersambung ke tanah.","…atau menyentuh kawat sambil menyentuh tiang yang tersambung ke tanah.","KAWAT + TIANG","","*","tiang"),
("Yang paling rawan burung besar seperti elang, karena sayapnya lebar.","Yang paling rawan burung besar seperti elang, karena sayapnya lebar.","ELANG PALING RAWAN","","*","elang"),
("Di Amerika, diperkirakan sampai sebelas juta burung mati tersengat setiap tahun.","Di Amerika, diperkirakan sampai sebelas juta burung mati tersengat setiap tahun.","s.d. 11,6 JUTA / TAHUN","","*","sebelas juta"),
("Makanya ada tiang yang dipasangi pelindung isolator, biar burung lebih aman.","Makanya ada tiang yang dipasangi pelindung isolator, biar burung lebih aman.","PELINDUNG ISOLATOR","","*","pelindung"),
("Buat kita: jangan pernah dekati kabel ini. Kaki kita napak tanah, jadi beda tegangannya penuh!","Buat kita: jangan pernah dekati kabel ini. Kaki kita napak tanah, jadi beda tegangannya penuh!","JANGAN DIDEKATI","","*","jangan"),
("Selamat, kamu udah tahu kenapa burung nggak kesetrum di kabel listrik!","Selamat, kamu udah tahu kenapa burung nggak kesetrum di kabel listrik!","","","*","Selamat"),
("Follow, besok kita bongkar yang lain…","Follow, besok kita bongkar yang lain…","","","*","Follow"),
]
D={"slug":"burung-kabel-pln","hook":"KOK NGGAK KESETRUM?!","lines":[r[0] for r in R],"tts":[r[1] for r in R],"chips":[r[2] for r in R],"problems":[r[3] for r in R],"stageKeys":[r[4] for r in R],"keys":[r[5] for r in R]}
st=[];t=.25;du=[]
for l in D["lines"]:
    x=round(.31*len(l.split())+.35,3);st.append(round(t,3));du.append(x);t+=x+.06
D["starts"]=st;D["durs"]=du;D["total"]=round(t+1.2,3)
json.dump(D,open("/home/claude/zl/bird/data.json","w"),ensure_ascii=False,indent=1)
print(len(R),D["total"])
