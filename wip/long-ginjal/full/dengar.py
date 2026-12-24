import json,os,base64,urllib.request
b={"contents":[{"parts":[{"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open('/tmp/mix.mp3','rb').read()).decode()}},{"text":"Kamu penata suara video edukasi. Dengarkan seluruh audio (±8:46). Jawab ringkas bahasa Indonesia dengan menit:detik: (1) di mana narasi tertutup atau sulit didengar karena musik/efek; (2) efek suara yang mengganggu, terlalu keras, atau terdengar seperti gangguan teknis; (3) bagian musik yang tidak nyaman atau sumbang; (4) kata narasi yang salah ucap. Hanya yang benar-benar terdengar."}]}],"generationConfig":{"temperature":0.1}}
for m in ("gemini-3.5-flash","gemini-3.8-flash","gemini-3.7-flash","gemini-3.6-flash","gemini-3.5-flash-lite","gemini-3.1-flash-lite"):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ['GEMINI_API_KEY']}),timeout=280));print(m);print(r['candidates'][0]['content']['parts'][-1]['text']);break
    except Exception as e:print(m,str(e)[:80])
