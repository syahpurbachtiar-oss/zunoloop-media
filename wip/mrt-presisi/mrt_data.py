import json
R=[
("Kereta MRT ini berhenti pas di depan pintu peron… padahal masinisnya nggak ngerem!","Kereta Em Er Te ini berhenti pas di depan pintu peron… padahal masinisnya nggak ngerem!","","","*","nggak ngerem"),
("Ini MRT Jakarta: enam gerbong, tiga belas stasiun, pakai sistem sinyal CBTC buatan Jepang.","Ini Em Er Te Jakarta: enam gerbong, tiga belas stasiun, pakai sistem sinyal Ce Be Te Ce buatan Jepang.","CBTC","","*","CBTC"),
("CBTC artinya kereta terus ngobrol lewat radio dengan antena di samping rel.","Ce Be Te Ce artinya kereta terus ngobrol lewat radio dengan antena di samping rel.","RADIO TERUS-MENERUS","","*","radio"),
("Antena itu tersambung ke pusat kendali, yang tahu posisi semua kereta tiap saat.","Antena itu tersambung ke pusat kendali, yang tahu posisi semua kereta tiap saat.","PUSAT KENDALI","","*","posisi"),
("Posisinya dari mana? Di rel ada penanda, transponder, yang terbaca saat kereta lewat di atasnya.","Posisinya dari mana? Di rel ada penanda, transponder, yang terbaca saat kereta lewat di atasnya.","TRANSPONDER DI REL","","*","transponder"),
("Di antara penanda, kereta menghitung putaran roda untuk tahu sudah jalan berapa jauh.","Di antara penanda, kereta menghitung putaran roda untuk tahu sudah jalan berapa jauh.","HITUNG PUTARAN RODA","","*","putaran roda"),
("Jadi komputer kereta tahu: titik henti tinggal berapa meter lagi.","Jadi komputer kereta tahu: titik henti tinggal berapa meter lagi.","JARAK KE TITIK HENTI","","*","berapa meter"),
("Sistem ATO lalu mengatur tenaga dan rem sendiri, melambat mulus sampai berhenti.","Sistem A Te O lalu mengatur tenaga dan rem sendiri, melambat mulus sampai berhenti.","ATO: TENAGA & REM","","*","rem sendiri"),
("Sementara ATP berjaga: kalau kereta terlalu cepat, rem langsung bekerja.","Sementara A Te Pe berjaga: kalau kereta terlalu cepat, rem langsung bekerja.","ATP PENGAMAN","","*","terlalu cepat"),
("Jarak antar kereta pun dijaga lewat blok bergerak, yang ikut melaju di belakang kereta.","Jarak antar kereta pun dijaga lewat blok bergerak, yang ikut melaju di belakang kereta.","BLOK BERGERAK","","*","blok bergerak"),
("Di stasiun bawah tanah, pintu kereta harus lurus dengan pintu kaca di peron.","Di stasiun bawah tanah, pintu kereta harus lurus dengan pintu kaca di peron.","PINTU HARUS LURUS","","*","lurus"),
("Kalau berhentinya meleset, pintunya nggak mau terbuka.","Kalau berhentinya meleset, pintunya nggak mau terbuka.","MELESET = TERKUNCI","","*","nggak mau terbuka"),
("Masinisnya tetap ada: mengawasi, buka-tutup pintu, dan ambil alih kalau darurat.","Masinisnya tetap ada: mengawasi, buka-tutup pintu, dan ambil alih kalau darurat.","MASINIS MENGAWASI","","*","mengawasi"),
("Selamat, kamu udah tahu cara MRT berhenti pas di depan pintu!","Selamat, kamu udah tahu cara Em Er Te berhenti pas di depan pintu!","","","*","Selamat"),
("Follow, besok kita bongkar yang lain…","Follow, besok kita bongkar yang lain…","","","*","Follow"),
]
D={"slug":"mrt-presisi","hook":"NYETIR SENDIRI?!","lines":[r[0] for r in R],"tts":[r[1] for r in R],"chips":[r[2] for r in R],"problems":[r[3] for r in R],"stageKeys":[r[4] for r in R],"keys":[r[5] for r in R]}
st=[];t=.25;du=[]
for l in D["lines"]:
    x=round(.31*len(l.split())+.35,3);st.append(round(t,3));du.append(x);t+=x+.06
D["starts"]=st;D["durs"]=du;D["total"]=round(t+1.2,3)
json.dump(D,open("/home/claude/zl/mrt/data.json","w"),ensure_ascii=False,indent=1)
print(len(R),D["total"])
