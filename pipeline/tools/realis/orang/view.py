import sys,asyncio,base64,threading,http.server,functools,numpy as np,os,struct
from mh import normals
W='/home/claude/tubuh'
def put(name,V,F,C=None,N=None):
    V=np.asarray(V,np.float32);F=np.asarray(F);N=normals(V,F) if N is None else N;C=np.full_like(V,.6) if C is None else np.broadcast_to(np.asarray(C,np.float32),V.shape)
    I=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]).astype(np.uint32) if F.shape[1]==4 else F.astype(np.uint32);I=I[(I[:,0]!=I[:,2])&(I[:,1]!=I[:,2])]
    os.makedirs(W+'/tmp',exist_ok=True)
    with open(f'{W}/tmp/{name}.bin','wb') as f: f.write(struct.pack('<II',len(V),I.size));f.write(V.tobytes());f.write(np.asarray(N,np.float32).tobytes());f.write(np.ascontiguousarray(C).astype(np.float32).tobytes());f.write(I.tobytes())
    return f'tmp/{name}.bin'
def shot(items,views,out):
    from playwright.sync_api import sync_playwright
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=W);h.func.log_message=lambda *a,**k:None;s=http.server.ThreadingHTTPServer(('127.0.0.1',0),h);threading.Thread(target=s.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'http://127.0.0.1:{s.server_address[1]}/view.html');g.wait_for_function('window.ok');d=g.evaluate('([a,b])=>show(a,b)',[items,views]);open(out,'wb').write(base64.b64decode(d.split(',')[1]));b.close()
    s.shutdown()
