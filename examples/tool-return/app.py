from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
import json,re,sqlite3,pathlib,sys
from contextlib import closing
VERSION='v2'
DB,ROLE=sys.argv[1:3]
with closing(sqlite3.connect(DB)) as c, c:
 c.executescript("""
 CREATE TABLE IF NOT EXISTS loan(id INTEGER PRIMARY KEY,code TEXT UNIQUE,name TEXT);
 CREATE TABLE IF NOT EXISTS receipt(loan_id INTEGER PRIMARY KEY REFERENCES loan(id),stamp TEXT DEFAULT CURRENT_TIMESTAMP);
 INSERT OR IGNORE INTO loan VALUES(13,'T-03','手锯'),(14,'T-04','电钻'),(15,'T-05','扳手');
 """)
class Handler(BaseHTTPRequestHandler):
 def reply(self,code,data):
  raw=isinstance(data,bytes);body=data if raw else json.dumps(data).encode()
  self.send_response(code);self.send_header('Content-Type',('text/html' if raw else 'application/json')+'; charset=utf-8')
  self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
 def do_GET(self):
  if self.path=='/':return self.reply(200,pathlib.Path(__file__).with_name('index.html').read_bytes())
  if self.path!='/api/loans':return self.reply(404,{})
  with closing(sqlite3.connect(DB)) as c:
   c.row_factory=sqlite3.Row
   rows=c.execute('SELECT id,code,name,receipt.loan_id IS NOT NULL returned FROM loan LEFT JOIN receipt ON loan_id=id ORDER BY id').fetchall()
  self.reply(200,dict(version=VERSION,rows=list(map(dict,rows))))
 def do_PUT(self):
  m=re.fullmatch(r'/api/loans/([1-9][0-9]{0,6})/return',self.path)
  if not m or VERSION!='v2':return self.reply(404,{})
  if ROLE!='staff':return self.reply(403,{})
  ident=int(m[1])
  with closing(sqlite3.connect(DB)) as c,c:
   c.execute('PRAGMA foreign_keys=ON')
   if not c.execute('SELECT 1 FROM loan WHERE id=?',(ident,)).fetchone():return self.reply(404,{})
   n=c.execute('INSERT INTO receipt(loan_id) VALUES(?) ON CONFLICT(loan_id) DO NOTHING',(ident,)).rowcount
  self.reply(201 if n else 200,dict(id=ident,recorded=n))
s=ThreadingHTTPServer(('127.0.0.1',0),Handler)
print('http://127.0.0.1:'+str(s.server_port),flush=True);s.serve_forever()
