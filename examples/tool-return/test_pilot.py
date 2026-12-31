from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager,closing
import urllib.request as u, urllib.error, json,hashlib,tempfile,sys,subprocess,sqlite3,shutil,os
if not __debug__: raise RuntimeError('Do not use optimized Python: assertions are required')
api_only='--api-only' in sys.argv
if not api_only: from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parent
def req(url,path='',method='GET'):
 try:
  with u.urlopen(u.Request(url+'/api/loans'+path,method=method),timeout=5) as r:return r.status,json.load(r)
 except urllib.error.HTTPError as err:return err.code,None
def rows():
 with closing(sqlite3.connect(db)) as c:return c.execute('SELECT loan_id FROM receipt ORDER BY loan_id').fetchall()

def loan(url, code):
 status,payload=req(url)
 assert status==200
 matches=[row for row in payload['rows'] if row['code']==code]
 assert len(matches)==1, f'{code}: expected one matching API loan'
 match=matches[0]
 with closing(sqlite3.connect(db)) as c:
  expected=c.execute(
   'SELECT id,name,EXISTS(SELECT 1 FROM receipt WHERE loan_id=loan.id) FROM loan WHERE code=?',
   (code,)).fetchone()
 assert type(match['id']) is int and type(match['returned']) is int
 assert (match['id'],match['name'],match['returned'])==expected, f'{code}: API loan does not match SQLite'
 return match

def return_path(loan_id):
 return f'/{loan_id}/return'

@contextmanager
def serve(version,role='staff'):
 proc=subprocess.Popen([sys.executable,str(tmp/version/'app.py'),str(db),role],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
 try:
  url=proc.stdout.readline().strip();assert url.startswith('http://127.0.0.1:')
  assert req(url)[1]['version']==version
  yield url
 finally:proc.terminate();proc.wait(timeout=4)
with tempfile.TemporaryDirectory() as d:
 tmp=Path(d);db=tmp/'test.db'
 for version in ('v1','v2'):
  release=tmp/version;release.mkdir();source=(ROOT/'app.py').read_text(encoding='utf-8').replace("VERSION='v2'","VERSION='"+version+"'")
  (release/'app.py').write_text(source,encoding='utf-8')
  shutil.copyfile(ROOT/'index.html',release/'index.html')
  print('build',version,hashlib.sha256(source.encode()+(release/'index.html').read_bytes()).hexdigest())
 with serve('v1') as url:
  saw,drill,wrench=(loan(url,code)['id'] for code in ('T-03','T-04','T-05'))
  all_rows=sorted((ident,) for ident in (saw,drill,wrench))
  first_two=sorted((ident,) for ident in (saw,drill))
  missing=next(ident for ident in range(1,5) if ident not in (saw,drill,wrench))
  assert req(url,return_path(drill),'PUT')[0]==404 and rows()==[]
  print('v1 read-only, 0 receipts')
 if not api_only:
  p=sync_playwright().start()
  chrome=os.getenv('CHROMIUM')
  browser=p.chromium.launch(executable_path=chrome,headless=True)
  print('Chromium:',browser.version)
 with serve('v2') as url:
  selected=loan(url,'T-04')
  assert selected['id']==drill and selected['returned']==0
  assert req(url,return_path(missing),'PUT')[0]==404 and req(url,'/T-04/return','PUT')[0]==404 and rows()==[]
  if api_only:
   assert req(url,return_path(drill),'PUT')==(201,dict(id=drill,recorded=1))
   assert loan(url,'T-04')['returned']==1 and rows()==[(drill,)]
   print('T-04 resolved to loan',drill,'→ PUT 201 → GET persisted, DB',rows())
  else:
   page=browser.new_page(viewport={'width':375,'height':720});page.set_default_timeout(4500)
   actions=[];page.on('response',lambda r:actions.append((r.request.method,r.status)) if '/api/' in r.url else None)
   page.goto(url);q=page.get_by_role('searchbox')
   q.fill('XYZ');expect(page.locator('#cards')).to_contain_text('没有匹配')
   q.fill('T-04')
   expect(page.get_by_role('article')).to_have_count(1)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   page.keyboard.press('Tab');button=page.get_by_role('button');expect(button).to_be_focused()
   page.keyboard.press('Enter');expect(page.get_by_role('article')).to_contain_text('已归还 · 可借')
   assert rows()==[(drill,)] and actions==[('GET',200),('PUT',201),('GET',200)]
   print('375px search→keyboard return→readback',actions,'DB',rows())
   page.reload();expect(page.get_by_role('article').filter(has_text='T-04')).to_contain_text('可借')
   page.close()
   page=browser.new_page();page.set_default_timeout(4500);page.goto(url)
   expect(page.get_by_role('article').filter(has_text='T-04')).to_contain_text('已归还 · 可借')
   print('reload + new desktop session show persisted return')
  with ThreadPoolExecutor(2) as pool: codes=sorted(pool.map(lambda _:req(url,return_path(saw),'PUT')[0],range(2)))
  assert codes==[200,201] and rows()==first_two
  print('simultaneous PUT for same loan',codes,'DB',rows())
  if api_only:
   assert req(url,return_path(wrench),'PUT')[0]==201
   assert req(url,return_path(wrench),'PUT')[0]==200 and rows()==all_rows
   print('API retry, DB',rows())
  else:
   page.reload();q=page.get_by_role('searchbox');q.fill('T-05')
   observed=[]
   def drop_response(route):
    r=route.fetch(); observed.append(r.status);route.abort()
   page.route(f'**{return_path(wrench)}',drop_response)
   page.get_by_role('button').click()
   expect(page.get_by_role('status')).to_contain_text('T-05 已归还')
   assert observed==[201] and rows()==all_rows
   print('server committed then response dropped: recovered by GET',observed,'DB',rows())
   page.close()
 if not api_only:
  # Exercise a second failure after the write. Recovery must issue only GET.
  original=db;db=tmp/'unknown.db'
  with serve('v2') as url:
   page=browser.new_page(viewport={'width':375,'height':620})
   page.set_default_timeout(4500)
   page.goto(url);page.get_by_role('searchbox').fill('T-04')
   submit=page.get_by_role('button',name='标记归还')
   expect(submit).to_be_visible()
   writes=[]
   def drop_saved(route):
    writes.append(route.fetch().status);route.abort()
   page.route(f'**{return_path(drill)}',drop_saved)
   page.route('**/api/loans',lambda route:route.abort(),times=1)
   submit.click()
   expect(page.get_by_role('status')).to_contain_text('结果未知')
   expect(submit).to_be_disabled()
   page.get_by_role('button',name='只查归还结果').click()
   expect(page.get_by_role('article')).to_contain_text('已归还 · 可借')
   assert writes==[201] and rows()==[(drill,)]
   print('lost write reply and first GET, read-only recheck, one receipt')
   page.close()
  db=original
 with serve('v1') as url:
  assert req(url,return_path(drill),'PUT')[0]==404
  assert all(loan(url,code)['returned']==1 for code in ('T-03','T-04','T-05')) and rows()==all_rows
  print('rollback v2→v1 read-only, all 3 preserved')
 with serve('v2') as url:
  assert req(url,return_path(drill),'PUT')==(200,dict(id=drill,recorded=0)) and rows()==all_rows
  print('re-release v2, retry 200, 3 unchanged')
 db=tmp/'denied.db'
 with serve('v2','viewer') as url:
  if not api_only:
   page=browser.new_page();page.set_default_timeout(4500);page.goto(url);page.get_by_role('searchbox').fill('T-04')
   page.get_by_role('button').click();expect(page.get_by_role('status')).to_contain_text('无归还权限')
  assert req(url,return_path(loan(url,'T-04')['id']),'PUT')[0]==403 and rows()==[]
  print('viewer denied 403, 0 receipts in separate DB')
 if not api_only:browser.close();p.stop()
 print('PASS: API/DB only, browser not run' if api_only else 'PASS: browser + API/DB')
