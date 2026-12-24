import json,os,base64,urllib.request
b={"contents":[{"parts":[{"inlineData":{"mimeType":"video/mp4","data":base64.b64encode(open('/tmp/kecil.mp4','rb').read()).decode()},"videoMetadata":{"fps":1}},{"text":"""Kamu editor video edukasi yang sangat kritis. Tonton dan dengarkan video ini sampai habis (8:46, bahasa Indonesia, tema cara merusak ginjal secara satir). Jawab bahasa Indonesia, daftar dengan menit:detik, maksimal 20 butir, urut dari yang paling parah:
1. Gambar yang bertentangan dengan narasi, terlambat, atau datang sebelum kalimatnya.
2. Cacat yang benar-benar terlihat: benda tembus, terpotong, melayang, teks salah eja, teks menutup wajah.
3. Bagian yang terlalu lama tanpa perubahan atau membosankan.
4. Kalimat atau lelucon yang bisa disalahpahami sebagai anjuran berbahaya.
5. Kata narasi yang salah ucap.
Jangan memuji, jangan menebak; tulis hanya yang benar-benar terlihat atau terdengar."""}]}],"generationConfig":{"temperature":0.1}}
for m in ("gemini-3.6-flash","gemini-3.8-flash","gemini-3.7-flash","gemini-3.5-flash-lite"):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ['GEMINI_API_KEY']}),timeout=400));print(m);print(r['candidates'][0]['content']['parts'][-1]['text']);break
    except Exception as e:print(m,str(e)[:80])
