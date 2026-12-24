import json,os,base64,urllib.request,sys
b={"contents":[{"parts":[{"inlineData":{"mimeType":"video/mp4","data":base64.b64encode(open(sys.argv[1],'rb').read()).decode()},"videoMetadata":{"fps":3}},{"text":"""Kamu editor video edukasi yang sangat kritis. Tonton dan dengarkan pembuka video ini (±45 detik). Jawab bahasa Indonesia, sertakan detik.
1. Transkripsikan narasi persis; tandai kata yang terdengar salah ucap atau tidak jelas.
2. Apakah musik atau efek suara menutupi narasi? Di detik berapa?
3. Cacat gambar yang benar-benar terlihat (benda tembus, terpotong, melayang, teks salah/terpotong, wajah tertutup, kedip).
4. Momen gambar tidak cocok atau terlambat dibanding narasi.
5. Bagian paling lemah dan paling kuat. Jangan memuji tanpa alasan."""}]}],"generationConfig":{"temperature":0.1}}
for m in ("gemini-3.5-flash","gemini-3.6-flash","gemini-2.5-flash"):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ['GEMINI_API_KEY']}),timeout=240));print(m);print(r['candidates'][0]['content']['parts'][-1]['text']);break
    except urllib.error.HTTPError as e:
        print(m,e.code)
        if e.code==429 and m.endswith('3.5-flash'):continue
