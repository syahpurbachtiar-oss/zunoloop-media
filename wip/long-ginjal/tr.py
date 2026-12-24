import json,sys,os,base64,urllib.request
key=os.environ['GEMINI_API_KEY']
for f in sys.argv[1:]:
    b={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav" if f.endswith('wav') else "audio/mp3","data":base64.b64encode(open(f,'rb').read()).decode()}},{"text":"Transkripsikan kata per kata dari awal sampai akhir, termasuk kata pertama dan terakhir. Balas teksnya saja."}]}],"generationConfig":{"temperature":0}}
    r=json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":key}),timeout=120))
    print(f,'|',r['candidates'][0]['content']['parts'][-1]['text'].strip())
