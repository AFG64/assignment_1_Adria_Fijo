from pathlib import Path
import textwrap,html,json,subprocess,re,hashlib,datetime
R=Path.cwd(); D=R/'docs/assignment-2'; O=R/'output/pdf'; O.mkdir(exist_ok=True)
# Small deterministic PDF/SVG renderer, using only the Python standard library.
W,H=595.28,841.89
pages=[]; svgs=[]; stream=[]; svg=[]; links=[]; ims={}; current_links=[]
def esc(s): return s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
def text(x,y,s,size=10,bold=False,color='#202b36'):
    global stream,svg
    rgb=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    safe=s.encode('cp1252','replace').decode('cp1252')
    stream.append(f'BT /{"F2" if bold else "F1"} {size} Tf '+ ' '.join(map(str,rgb))+f' rg 1 0 0 1 {x} {H-y} Tm ({esc(safe)}) Tj ET')
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{html.escape(s)}</text>')
def rect(x,y,w,h,fill='#eef3f6',stroke='#a8b7c4'):
    def rgb(c):return ' '.join(str(int(c[i:i+2],16)/255) for i in (1,3,5))
    stream.append(f'{rgb(fill)} rg {rgb(stroke)} RG .6 w {x} {H-y-h} {w} {h} re B')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width=".6"/>')
def line(x,y,a,b):
    stream.append(f'.25 .38 .48 RG .8 w {x} {H-y} m {a} {H-b} l S')
    svg.append(f'<path d="M{x},{y} L{a},{b}" stroke="#40617a" fill="none"/>')
def arrow(x,y,a,b):
    import math
    line(x,y,a,b); angle=math.atan2(b-y,a-x)
    for sign in [-1,1]:line(a,b,a-5*math.cos(angle+sign*.5),b-5*math.sin(angle+sign*.5))
def para(y,s,size=10,width=96):
    for p in s.split('\n'):
        for row in textwrap.wrap(p,width=width,break_long_words=False,break_on_hyphens=False):
            text(40,y,row,size);y+=size*1.37
        y+=4
    return y

def head(num,title):
    global stream,svg,current_links
    stream=[];svg=[];current_links=[]
    text(40,35,'PICKY  /  ASSIGNMENT 2',9,True,'#416781');text(555,35,str(num),9)
    text(40,67,title,21,True)
    text(40,813,'Adria Fijo Garriga  |  Documentation prepared 29 November 2026',8,color='#536675')
def finish():
    pages.append('\n'.join(stream));links.append(current_links[:]);svgs.append('<svg xmlns="http://www.w3.org/2000/svg" width="595.28" height="841.89" viewBox="0 0 595.28 841.89" font-family="Arial, sans-serif">'+''.join(svg)+'</svg>')
def box(x,y,w,h,title,rows,size=9):
    rect(x,y,w,h);text(x+8,y+17,title,10,True)
    for i,s in enumerate(rows):text(x+8,y+33+i*(size+3),s,size)
def link(y,label,url):
    text(40,y,label,9,False,'#165b8c');current_links.append((40,y-10,550,y+3,url))
    svg.append(f'<a href="{html.escape(url,quote=True)}"><rect x="40" y="{y-10}" width="510" height="14" fill="transparent"/></a>')
def image_file(x,y,w,h,path):
    key='Im'+str(len(ims));tmp=Path('/tmp')/(key+'-picky.jpg')
    subprocess.run(['sips','-s','format','jpeg',str(path),'--out',str(tmp)],stdout=subprocess.DEVNULL,check=True)
    out=subprocess.check_output(['sips','-g','pixelWidth','-g','pixelHeight',str(tmp)],text=True)
    dims=[int(v) for v in re.findall(r'pixel(?:Width|Height): (\d+)',out)]
    ims[key]=(tmp.read_bytes(),dims)
    stream.append(f'q {w} 0 0 {h} {x} {H-y-h} cm /{key} Do Q')
    import base64
    svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/jpeg;base64,{base64.b64encode(tmp.read_bytes()).decode()}"/>')
BASE='https://github.com/AFG64/assignment_1_Adria_Fijo'; LIVE='https://afijoieu2024ui.z28.web.core.windows.net'
head(1,'From one process to two services')
y=para(96,'Picky keeps a restaurant catalog, a personal saved list and dining history. Assignment 2 keeps Python and Flask, but moves the two domains into separate containers and SQL databases. The static browser UI calls both APIs. This report records the implementation verified at technical release a2c4db3 on 29 November. The submission tag identifies the final graded release; access links are on page 5.',width=96)
text(40,178,'Before  /  Assignment 1',12,True)
box(40,191,230,76,'Browser and Flask',['Server-rendered templates','backend/web.py calls both domain modules'])
box(326,191,229,76,'One SQLite database',['Seven domain tables in one file','Bills stored under DATA_DIR/bills/'])
arrow(270,229,326,229)
text(40,296,'After  /  Assignment 2',12,True)
box(170,310,255,51,'Browser with static ui/',['Storage website; configurable API base URLs'])
box(40,400,225,65,'Restaurants API',['Catalog, saved places, images, emails','Own SQL login; JSON API'])
box(330,400,225,65,'Dining API',['Visits, ordered items, bill bytes','Own SQL login; JSON API'])
arrow(220,361,155,400);arrow(375,361,442,400)
text(65,389,'HTTPS + CORS',8);text(426,389,'HTTPS + CORS',8)
arrow(265,419,330,419);arrow(330,450,265,450)
text(273,412,'DELETE',7);text(275,463,'GET/PUT',7)
box(40,505,225,48,'Restaurants database',['Four domain tables; no Dining access'])
box(330,505,225,48,'Dining database',['Three domain tables; external saved ID'])
arrow(150,465,150,505);arrow(440,465,440,505)
y=para(589,'ADR-2 held: catalog and saved entries stay together, while visits, items and bills belong to Dining. The old cross-domain SQLite foreign key is now a plain saved_restaurant_id in Dining. It is not a foreign key to the other database.\nA new visit reaches Dining first. Dining GETs the saved entry and PUTs its visited status in Restaurants before inserting its own visit. Restaurants deletion commits saved-entry removal first, then DELETEs Dining history. Neither service opens the other database. Peer URLs and default 2-second socket timeouts come from environment variables.',width=96)
link(753,'Contracts and HTTP flow: API map and coordination guide',BASE+'/blob/main/docs/assignment-2/SERVICE_COORDINATION.md')
finish()
head(2,'Deployment and operation')
y=para(96,'All application resources are in rg-afijo-ieu2024, France Central. Initial setup is defined in Bicep and the guarded setup script. After setup, main releases run through GitHub Actions. The diagram names the actual resources, not proposed placeholders.',width=96)
box(40,160,230,58,'GitHub repository',['AFG64/assignment_1_Adria_Fijo','Feature branch -> PR -> main'])
box(325,160,230,58,'GitHub Actions',['ci.yml gates the exact main SHA','cd.yml publishes and deploys after CI'])
arrow(270,190,325,190)
box(325,248,230,58,'GHCR',['ghcr.io/afg64/picky-restaurants:<SHA>','ghcr.io/afg64/picky-dining:<SHA>'])
arrow(440,218,440,248)
box(40,248,230,58,'afijo-ieu2024-github',['Main-only OIDC; no Azure password','Contributor limited to resource group'])
line(325,205,290,205);line(290,205,290,275);arrow(290,275,270,275)
box(40,345,515,150,'afijo-ieu2024-env  /  Consumption',[
'afijo-ieu2024-restaurants                 afijo-ieu2024-dining',
'0.25 CPU / 0.5 GiB each; min 0, max 1 replica',
'Each receives only its own DATABASE_URL as a secret reference',
'Public HTTPS ingress; application CORS restricted to UI origin',
'Stdout request/startup logs -> afijo-ieu2024-logs (Log Analytics)'],size=10)
arrow(440,306,440,345);arrow(153,306,153,345)
box(40,525,515,62,'afijo-ieu2024-sql',[
'afijo-ieu2024-restaurants-db       afijo-ieu2024-dining-db',
'Isolated contained users; GP serverless Gen5; 0.5-1 vCore'],size=10)
arrow(153,495,153,525);arrow(440,495,440,525)
box(40,615,515,50,'afijoieu2024ui  /  Storage static website',[
'Actions uploads ui/ and public config after both API health/version checks'])
arrow(555,190,570,190);line(570,190,570,640);arrow(570,640,555,640)
para(693,'Containers scale to zero. SQL free offer fixes auto-pause at 60 minutes and size at 32 GiB, with AutoPause on exhaustion. Startup retries SQL connections with backoff and runs migrations. Initial requests may return 503 while SQL resumes. Blob storage and retained logs still have usage costs. At 100x traffic, capacity, migration concurrency and budgets need measurement and redesign (ADR-8).',size=9,width=110)
link(775,'Live Picky UI',LIVE)
link(791,'Initial Azure setup and operation',BASE+'/blob/main/docs/assignment-2/AZURE_OPERATIONS.md')
finish()
head(3,'The database owned by each service')
text(40,96,'Restaurants  /  001_init.sql',12,True)
# Full domain columns, grouped to keep field names legible.
box(40,110,310,255,'restaurants',[
'id int PK IDENTITY; title nvarchar(300)',
'category_name nvarchar(200); description nvarchar(max)',
'address, street nvarchar(300); city nvarchar(200)',
'postal_code nvarchar(30); state nvarchar(200)',
'country_code nvarchar(10); latitude, longitude float',
'phone nvarchar(100); website nvarchar(2000)',
'total_score float; reviews_count int DEFAULT 0',
'price int; menu nvarchar(max); image_url nvarchar(2000)',
'created_at datetime2 DEFAULT SYSUTCDATETIME()'],size=9)
box(375,110,180,125,'saved_restaurants',[
'id int PK IDENTITY',
'restaurant_id int FK UNIQUE',
'status nvarchar(20)',
'rating float; notes nvarchar(2000)',
'would_go_back bit',
'saved_at datetime2'],size=8)
box(375,250,180,52,'restaurant_images',[
'id int PK IDENTITY; restaurant_id int FK','image_url nvarchar(2000)'],size=8)
box(375,314,180,52,'restaurant_emails',[
'id int PK IDENTITY; restaurant_id int FK','email nvarchar(320)'],size=8)
arrow(350,161,375,161);arrow(350,276,375,276);arrow(350,341,375,341)
text(40,386,'Restaurant -> saved: 1 to 0..1; images/emails: 1 to many. Local FKs cascade.',9)
text(40,422,'Dining  /  001_init.sql + 002_add_item_line_total.sql',12,True)
box(40,436,245,170,'visits',[
'id int PK IDENTITY',
'saved_restaurant_id int EXTERNAL ID',
'visit_date date; rating float',
'notes nvarchar(2000)',
'total_amount decimal(12,2)',
'number_of_people int; would_go_back bit',
'created_at datetime2',
'Index: ix_visits_saved (saved_restaurant_id)'],size=9)
box(310,436,245,170,'visit_items',[
'id int PK IDENTITY; visit_id int FK',
'item_name nvarchar(300)',
'quantity int DEFAULT 1; unit_price decimal(12,2)',
'rating float; notes nvarchar(2000)',
'line_total decimal(23,2)',
'COMPUTED: quantity * unit_price',
'PERSISTED; nullable when price unknown'],size=9)
arrow(285,475,310,475)
box(40,626,515,97,'bills',[
'id int PK IDENTITY; visit_id int FK; content varbinary(max) NOT NULL (1 byte to 5 MiB)',
'media_type nvarchar(100); original_name nvarchar(255)',
'extracted_total decimal(12,2); extracted_text nvarchar(max); uploaded_at datetime2'],size=10)
arrow(160,606,160,626)
para(748,'Visits -> items/bills: 1 to many, ON DELETE CASCADE. Both databases also contain health_probe (id bigint IDENTITY PK, token nvarchar(40)) and runner-created schema_migrations (version nvarchar(200) PK, checksum char(64), applied_at datetime2). No cross-database FK exists.',size=9,width=112)
finish()
head(4,'Populated Azure migration evidence')
para(96,'The original before and after bundles remain unchanged. Before was captured on 26 November at deployed 0d313d7; after was captured on 29 November at deployed ad03e5c, before the later a2c4db3 release. These capture dates are not deployment dates. Both bundles include raw responses, screenshots, metadata, startup logs and checksums.',width=96)
text(40,170,'Before  /  001',11,True);text(305,170,'After  /  002',11,True)
# Crop-free scaled originals with true aspect ratio.
for x,folder,name in [(40,'2026-11-26-before-002','visit-before.png'),(305,'2026-11-29-after-002','visit-after.png')]:
    path=D/'evidence'/folder/name
    out=subprocess.check_output(['sips','-g','pixelWidth','-g','pixelHeight',str(path)],text=True)
    a,b=[int(v) for v in re.findall(r'pixel(?:Width|Height): (\d+)',out)]
    image_file(x,184,250,250*b/a,path)
# Images are actual selected evidence; original files are never altered.
text(40,405,'Preservation comparison',12,True)
rows=[('IDs','Restaurant 15 / saved 1 / visit 1 / item 1 / bill 1'),('Visit','2026-11-01; rating 4; original notes retained'),('Item','Quantity 2; unit price 3.50; added line_total 7.00'),('Bill','648 identical PDF bytes before and after; SQL-stored content')]
for i,(a,b) in enumerate(rows):
    y=420+i*24;rect(40,y,515,24,fill='#f5f7f9');text(48,y+16,a,9,True);text(130,y+16,b,9)
para(538,'Bill SHA-256: abc73e5230c4d7659f95e0f4871c4e1aa3d77f16d49d2c2bea3c469e46ead63e',size=8,width=116)
text(40,578,'Actual Azure startup excerpt  /  UTC',12,True)
box(40,592,515,94,'afijo-ieu2024-dining',[
'2026-11-27T20:57:42.883Z  migrations committed applied=1',
'2026-11-27T20:57:42.883Z  migration applied version=002_add_item_line_total.sql',
'2026-11-27T22:04:23.044Z  migrations committed applied=0'],size=9)
para(709,'002 alters the populated table in place. Startup logs show the new migration once and no changes on a later start. Original response fields and bill bytes match independently; API output alone is not a direct SQL ledger dump. The immutable 001 checksums also match.',size=9,width=110)
link(768,'Migration deployment run 46066675912  /  main at ad03e5c',BASE+'/actions/runs/46066675912')
finish()
head(5,'Verified operation and submission access')
text(40,98,'Pipeline and fresh checks  /  29 November',12,True)
para(119,'GitHub returned 29 runs; each attempt endpoint was checked: 29 attempts, all successful. Main CD 46298861572 passed at a2c4db369a0d706fa835dad92f8d896aeceda8c4. No genuine failed-and-fixed run exists in the available history. That required evidence remains missing; local setup failures are not workflow failures.',size=9,width=110)
para(190,'The 29 November technical-review capture records 272 passing unit tests, per-module coverage floors, Python/JS/workflow lint, contracts, Bicep and all seven local SQL/HTTP suites. Live UI and both own-SQL health versions match a2c4db3; original baseline fields, total 7.00 and bill bytes match. Both professors have group Reader access. A cold Dining UI read recovered with Retry visit history.',size=9,width=110)
link(260,'Successful main CD 46298861572',BASE+'/actions/runs/46298861572')
text(40,289,'Actual local stopped-peer capture',12,True)
image_file(40,304,238,147.2,D/'evidence/2026-11-29-technical-review/local-peer-failure.png')
box(294,304,261,113,'Dining while Restaurants was stopped',[
'GET /health -> 200; history GET -> 200',
'Visit POST -> 503 peer_unavailable',
'retryable=false; no visit recorded',
'Peer restored; new visit POST -> 201',
'Synthetic saved/catalog records removed',
'Both own health checks -> 200'],size=8)
para(467,'Actual browser error at left; raw headers, bodies, timings and restoration are saved in local-http.json. This used isolated picky-review local data, not Azure. The screenshot shows the form error and still-readable existing history. Tests also verified cleanup_pending deletion and repeat cleanup.',size=8,width=132)
# The narrow caption above is positioned below the image, separately from the response box.
text(40,512,'AI acknowledgment',12,True)
para(533,'I acknowledge the use of OpenAI Codex as a supporting tool for development, debugging, testing and documentation. AI assisted with implementation and technical troubleshooting. A summary of its use is provided in AI_USAGE.md.',size=9,width=110)
text(40,635,'Submission and teacher access',12,True)
para(657,'Repository, report and evidence are publicly readable. The submission tag identifies the exact graded main commit; its full SHA is available through the tagged-commit link. The live UI release metadata and both service health endpoints report the deployed SHA.',size=9,width=110)
link(715,'Repository and complete submission files',BASE+'/tree/submission')
link(734,'Tagged commit / full submission SHA',BASE+'/commit/submission')
link(753,'Public report PDF',BASE+'/blob/submission/output/pdf/picky-assignment-2-report.pdf')
link(778,'Live Picky and operating instructions',LIVE)
finish()
# PDF objects, content and hyperlink annotations.
objs=[b'',b'',b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>',b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>']
def add(v):objs.append(v);return len(objs)
image_ids={}
for name,(data,(w,h)) in ims.items():image_ids[name]=add(f'<< /Type /XObject /Subtype /Image /Width {w} /Height {h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {len(data)} >>\nstream\n'.encode()+data+b'\nendstream')
kids=[]
for p,ls in zip(pages,links):
    data=p.encode('cp1252');cid=add(f'<< /Length {len(data)} >>\nstream\n'.encode()+data+b'\nendstream');ann=[]
    for x,y,a,b,url in ls:ann.append(add(f'<< /Type /Annot /Subtype /Link /Rect [{x} {H-b} {a} {H-y}] /Border [0 0 0] /A << /S /URI /URI ({esc(url)}) >> >>'.encode()))
    resources=' '.join(f'/{k} {v} 0 R' for k,v in image_ids.items())
    kids.append(add(f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> /XObject << {resources} >> >> /Contents {cid} 0 R /Annots [{" ".join(str(a)+" 0 R" for a in ann)}] >>'.encode()))
objs[0]=b'<< /Type /Catalog /Pages 2 0 R >>';objs[1]=f'<< /Type /Pages /Count {len(kids)} /Kids [{" ".join(str(k)+" 0 R" for k in kids)}] >>'.encode()
out=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n');offsets=[0]
for i,o in enumerate(objs,1):offsets.append(len(out));out.extend(f'{i} 0 obj\n'.encode()+o+b'\nendobj\n')
xref=len(out);out.extend(f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode())
for off in offsets[1:]:out.extend(f'{off:010} 00000 n \n'.encode())
out.extend(f'trailer << /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF'.encode());(O/'picky-assignment-2-report.pdf').write_bytes(out)
(D/'REPORT.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Picky Assignment 2 report</title><style>body{margin:0;background:#e8edf1}section{width:595.28pt;height:841.89pt;background:white;margin:20px auto;box-shadow:0 2px 6px #aaa}svg{width:100%;height:100%}@page{size:A4;margin:0}@media print{body{background:white}section{margin:0;box-shadow:none;break-after:page}}</style>'+''.join('<section>'+s+'</section>' for s in svgs)+'</html>')
(D/'diagrams').mkdir(exist_ok=True)
for i,name in enumerate(['architecture','deployment','databases']):(D/'diagrams'/f'{name}.svg').write_text(svgs[i])
print('Generated 5 pages, editable HTML and 3 SVG diagram sheets')
