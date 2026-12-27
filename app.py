"""Local-only web UI; no web framework or internet requests."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, threading, webbrowser
from rag import Index, answer, model_status, PDF, ROOT, MODEL
INDEX=Index()
LOCK=threading.Lock()

class Handler(BaseHTTPRequestHandler):
    def send(self,data,kind="application/json; charset=utf-8",status=200):
        self.send_response(status)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(len(data)))
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(data)
    def js(self,obj,status=200):
        self.send(json.dumps(obj,ensure_ascii=False).encode(),status=status)
    def do_GET(self):
        if self.path=="/": self.send((ROOT/"index.html").read_bytes(),"text/html; charset=utf-8")
        elif self.path=="/document.pdf": self.send(PDF.read_bytes(),"application/pdf")
        elif self.path=="/health":
            try: ready=model_status()
            except RuntimeError: ready=False
            self.js({"pages":INDEX.pages,"chunks":len(INDEX.chunks),"model":MODEL,"ready":ready})
        else: self.js({"error":"Not found"},404)
    def do_POST(self):
        if self.path!="/ask": return self.js({"error":"Not found"},404)
        try:
            # Same-origin JSON only, no cloud endpoint.
            if self.headers.get("Origin") not in (None,"http://127.0.0.1:8765"):
                return self.js({"error":"Invalid origin"},403)
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<10000: raise ValueError("Invalid request size")
            obj=json.loads(self.rfile.read(n))
            q=str(obj.get("question","")).strip()
            if not 0<len(q)<=1000: raise ValueError("Question must be 1–1000 characters.")
            with LOCK: result=answer(INDEX,q,obj.get("method","bm25"))
            self.js(result)
        except (ValueError,RuntimeError) as e: self.js({"error":str(e)},400)
    def log_message(self,*args): pass

if __name__=="__main__":
    server=ThreadingHTTPServer(("127.0.0.1",8765),Handler)
    print(f"CampusLocal | {INDEX.pages} pages | {len(INDEX.chunks)} passages | http://127.0.0.1:8765")
    threading.Timer(.8,lambda:webbrowser.open("http://127.0.0.1:8765")).start()
    try: server.serve_forever()
    except KeyboardInterrupt: server.server_close()
