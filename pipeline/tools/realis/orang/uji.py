import sys,json,base64,threading,http.server,functools
def uji(v,out,W=1800,H=1000):
    from playwright.sync_api import sync_playwright
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/tubuh');h.func.log_message=lambda *a,**k:None;s=http.server.ThreadingHTTPServer(('127.0.0.1',0),h);threading.Thread(target=s.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print(m.text[:500]) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{s.server_address[1]}/uji.html');g.wait_for_function('window.ok');d=g.evaluate('([v,W,H])=>uji(v,W,H)',[v,W,H]);open(out,'wb').write(base64.b64decode(d.split(',')[1]));b.close()
    s.shutdown()
if __name__=='__main__': uji(eval(sys.argv[1]),sys.argv[2])
