"""Servidor local, sem dependências externas. Python 3.10+."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import json, os, re, urllib.request, urllib.error
from pathlib import Path
from urllib.parse import urlsplit, unquote
ROOT=Path(__file__).resolve().parent
def load_env():
    path=ROOT/'.env'
    if not path.exists(): return
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        line=line.strip()
        if not line or line.startswith('#') or '=' not in line: continue
        name,value=line.split('=',1)
        name=name.strip(); value=value.strip()
        if len(value)>=2 and value[0]==value[-1] and value[0] in ('"', "'"): value=value[1:-1]
        if name in {'GROQ_API_KEY','OLLAMA_BASE_URL','GROQ_BASE_URL'}:
            os.environ.setdefault(name,value)
load_env()
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def public_path(self):
        return unquote(urlsplit(self.path).path) in {'/','/index.html','/app.js','/ai.js','/orchestra.js','/musiclab.js','/assets/logo.svg'}
    def do_GET(self):
        if not self.public_path(): return self.send_error(404)
        return super().do_GET()
    def do_HEAD(self):
        if not self.public_path(): return self.send_error(404)
        return super().do_HEAD()
    def do_POST(self):
        try:
            if self.path != '/api/chat': return self.send_error(404)
            if self.headers.get('Origin') not in (None,'http://127.0.0.1:8765','http://localhost:8765'): return self.send_error(403)
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=65536: return self.send_error(413)
            d=json.loads(self.rfile.read(n)); kind=d['kind']; model=d['model']; messages=d['messages']
            if not isinstance(model,str) or not model or len(model)>150: raise ValueError('Modelo inválido')
            if kind=='ollama': url=os.environ.get('OLLAMA_BASE_URL','http://127.0.0.1:11434').rstrip('/')+'/api/chat'; payload={'model':model,'messages':messages,'stream':False,'options':{'temperature':d.get('temperature',0.5)}}; headers={}
            elif kind=='groq':
                key=os.environ.get('GROQ_API_KEY');
                if not key: raise ValueError('Preencha GROQ_API_KEY no arquivo .env e reinicie o servidor.')
                url=os.environ.get('GROQ_BASE_URL','https://api.groq.com/openai/v1').rstrip('/')+'/chat/completions'; payload={'model':model,'messages':messages,'temperature':d.get('temperature',0.5),'max_completion_tokens':4096}; headers={'Authorization':'Bearer '+key}
            else: raise ValueError('Provedor inválido')
            req=urllib.request.Request(url,data=json.dumps(payload).encode(),headers={'Content-Type':'application/json','Accept':'application/json','User-Agent':'WMK-Future-Instrument-Factory/1.0.0',**headers})
            with urllib.request.urlopen(req,timeout=120) as r: out=json.load(r)
            answer=out['message']['content'] if kind=='ollama' else out['choices'][0]['message']['content']; self.reply(200,{'content':answer})
        except urllib.error.HTTPError as e:
            raw=e.read(8192).decode('utf-8',errors='replace')
            try:
                data=json.loads(raw); err=data.get('error',data)
                detail=err.get('message',str(err)) if isinstance(err,dict) else str(err)
            except (ValueError, AttributeError):
                detail=re.sub(r'<[^>]*>',' ',raw)
            key=os.environ.get('GROQ_API_KEY','')
            if key: detail=detail.replace(key,'[OCULTO]')
            detail=re.sub(r'gsk_[A-Za-z0-9_-]+','[OCULTO]',detail)
            detail=' '.join(detail.split())[:1200]
            hints={401:'Verifique a chave no .env.',403:'Verifique permissões do modelo, organização/projeto ou bloqueio de rede.',429:'Limite de uso atingido.'}
            msg=f'Provedor HTTP {e.code}: {detail or "Sem detalhe"}. {hints.get(e.code,"")}'
            print(msg,flush=True)
            self.reply(502,{'error':msg,'provider_status':e.code})
        except urllib.error.URLError as e:
            self.reply(502,{'error':'Não foi possível conectar ao provedor. Verifique rede e endereço.'})
        except Exception as e: self.reply(400,{'error':str(e)})
    def reply(self,code,obj):
        b=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(code);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
if __name__=='__main__':
    print('WMK: http://127.0.0.1:8765');ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
