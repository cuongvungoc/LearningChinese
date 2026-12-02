"""QA qua Chrome thật. Phụ thuộc phát triển: python -m pip install playwright.
Không cài trình duyệt mới; dùng Chrome/Edge có sẵn. Chạy từ bất kỳ thư mục nào.
"""
from pathlib import Path
import json, sys, traceback, re, os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding='utf-8')
OUT=ROOT/'test-artifacts'; OUT.mkdir(exist_ok=True)
RESULTS=[]

def check(name, fn):
    try:
        detail=fn()
        RESULTS.append(dict(name=name,status='PASS',detail=detail or ''))
        print('PASS', name, flush=True)
    except Exception as exc:
        RESULTS.append(dict(name=name,status='FAIL',detail=str(exc)))
        print('FAIL',name, str(exc),flush=True)

def expect(value, msg='Assertion failed'):
    if not value: raise AssertionError(msg)

with sync_playwright() as p:
    chrome=next((path for path in [os.environ.get('CHROME_PATH',''),'C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'] if path and Path(path).exists()),None)
    if not chrome: raise SystemExit('Set CHROME_PATH to an installed Chrome/Edge executable.')
    browser=p.chromium.launch(executable_path=chrome,headless=True)
    ctx=browser.new_context(accept_downloads=True,locale='vi-VN',timezone_id='Asia/Ho_Chi_Minh',viewport=dict(width=1440,height=1000),offline=True)
    ctx.set_default_timeout(6000)
    page=ctx.new_page(); errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    url=(ROOT/'index.html').as_uri()
    page.goto(url)
    def js(code): return page.evaluate(code)
    def route(s):
        if page.evaluate('location.hash')=='#'+s:
            page.evaluate('location.hash="__qa_refresh__"')
            page.wait_for_timeout(30)
        page.evaluate('(r)=>location.hash=r',s)
        page.wait_for_timeout(70)
    def domain_tests():
        tests=js(r'''() => {
          const {Core:C,course:c}=ChineseApp, m=C.maps(c),out=[];
          const t=(name,fn)=>{try{if(!fn())throw Error('false');out.push({name,status:'PASS'});}catch(e){out.push({name,status:'FAIL',detail:e.message});}};
          const fresh=()=>C.defaults(c,new Date(2026,11,1,9));
          t('Content validator',()=>C.validateCourse(c).length===0);
          t('Content inventory',()=>c.weeks.length===24&&c.lessons.length===72&&c.vocabulary.length===631&&c.assessments.filter(a=>a.kind==='lesson').every(a=>a.questions.length===6)&&c.assessments.filter(a=>a.kind==='week').every(a=>a.questions.length===10));
          t('Every question correct and incorrect by ID',()=>c.assessments.every(a=>a.questions.every(q=>q.type==='reorder'?C.grade(q,q.acceptedTokenSequences[0])&&!C.grade(q,[]):C.grade(q,q.correctOptionId)&&!C.grade(q,'missing'))));
          t('Reordered options still grade',()=>{let q=C.clone(c.assessments[0].questions[0]);q.options.reverse();return C.grade(q,q.correctOptionId);});
          t('Duplicate tokens and alternate valid sequences',()=>{const q={type:'reorder',tokens:[{id:'a',label:'我'},{id:'b',label:'看'},{id:'c',label:'我'}],acceptedTokenSequences:[['a','b','c'],['b','a','c']]};return C.grade(q,['c','b','a'])&&C.grade(q,['b','c','a'])&&!C.grade(q,['a','b','a'])&&!C.grade(q,['a','b','x']);});
          t('4/6 cannot pass, 5/6 passes exact threshold',()=>!C.pass({correct:4,total:6})&&C.pass({correct:5,total:6})&&!C.pass({correct:79,total:99}));
          t('No confirmation means no completion',()=>{let s=fresh(),l=c.lessons[0];s.lessonProgress[l.id]={startedAt:s.updatedAt,contentConfirmedAt:null,completedAt:null};C.recordAssessment(s,m.assessments.get(l.assessmentId),6,c);return !s.lessonProgress[l.id].completedAt&&Object.keys(s.reviewState).length===0;});
          t('First completion registers next local midnight once',()=>{let s=fresh(),l=c.lessons[0],now=new Date(2026,11,1,23,50);s.lessonProgress[l.id]={startedAt:s.updatedAt,contentConfirmedAt:s.updatedAt,completedAt:null};C.recordAssessment(s,m.assessments.get(l.assessmentId),5,c,now);const before=JSON.stringify(s.reviewState);C.recordAssessment(s,m.assessments.get(l.assessmentId),4,c,now);return s.lessonProgress[l.id].completedAt&&before===JSON.stringify(s.reviewState)&&Object.values(s.reviewState).every(r=>new Date(r.dueAt).getHours()===0&&C.localDate(new Date(r.dueAt))==='2026-12-02')&&s.assessmentProgress[l.assessmentId].bestScore.correct===5&&s.assessmentProgress[l.assessmentId].latestScore.correct===4&&s.assessmentProgress[l.assessmentId].attemptCount===2;});
          t('Same attempt ID is idempotent',()=>{let s=fresh(),a=c.assessments[0];C.recordAssessment(s,a,3,c,new Date(),'same');C.recordAssessment(s,a,6,c,new Date(),'same');return s.assessmentProgress[a.id].attemptCount===1&&s.activityLog.length===1;});
          t('All remember stages and saturation',()=>[0,1,2,3,4,5].every(stage=>{let r=C.newReview('x');r.stage=stage;const next=C.review(r,true,new Date(2026,11,1,22,30));return next.stage===Math.min(5,stage+1)&&C.localDate(new Date(next.dueAt))===['2026-12-02','2026-12-04','2026-12-08','2026-12-15','2026-12-31','2026-12-31'][stage]&&new Date(next.dueAt).getHours()===0&&next.reviewCount===1;}));
          t('Forget resets and schedules ten minutes',()=>{const r=C.review({...C.newReview('x'),stage:4,reviewCount:8},false,new Date(2026,11,1,23,55));return r.stage===0&&r.lapseCount===1&&r.reviewCount===9&&Date.parse(r.dueAt)-new Date(2026,11,1,23,55).getTime()===600000;});
          t('Due snapshot and overdue count',()=>{let s=fresh();s.reviewState.a=C.newReview('a',new Date(2026,10,1));s.reviewState.b=C.newReview('b',new Date(2026,11,3));const ids=C.due(s,new Date(2026,11,1));s.reviewState.a.dueAt=new Date(2026,11,2).toISOString();return ids.length===1&&ids[0]==='a'&&C.due(s,new Date(2026,11,1)).length===0;});
          t('Local day around UTC midnight',()=>C.localDate(new Date('2026-12-01T18:30:00.000Z'))==='2026-12-02'&&C.localDate(new Date('2026-12-01T16:59:59.000Z'))==='2026-12-01');
          t('Streak today yesterday gap duplicates',()=>{const a=['2026-11-29','2026-11-30','2026-11-30'].map(localDate=>({localDate}));return C.streak(a,new Date(2026,11,1))===2&&C.streak(a,new Date(2026,11,2))===0&&C.streak([...a,{localDate:'2026-12-01'}],new Date(2026,11,1))===3;});
          t('Vietnamese normalization handles đ/Đ',()=>C.vi('Đường đến trường')==='duong den truong');
          t('Pinyin preserves ü and accepts v/u:',()=>C.py('lǜ')===C.py('lv')&&C.py('lv')===C.py('lu:')&&C.py('lu')!==C.py('lǜ')&&C.py('nǐ hǎo')==='ni hao');
          t('Valid backup roundtrip',()=>JSON.stringify(C.parseBackup(C.backup(fresh()),c))===JSON.stringify(fresh()));
          const invalid=(change)=>{const s=fresh();change(s);try{C.validateState(s,c);return false;}catch{return true;}};
          t('Reject versions, missing keys, unknown fields',()=>invalid(s=>s.schemaVersion=2)&&invalid(s=>s.contentVersion='future')&&invalid(s=>delete s.settings)&&invalid(s=>s.extra=1));
          t('Reject invalid settings and impossible dates',()=>invalid(s=>s.settings.dailyMinutes=22)&&invalid(s=>s.settings.showPinyin='yes')&&invalid(s=>s.settings.startDate='2026-02-30')&&invalid(s=>s.settings.chineseFontSize=999));
          t('Reject unknown/prototype dynamic IDs',()=>invalid(s=>s.lessonProgress.nope={})&&invalid(s=>s.lessonProgress=JSON.parse('{"__proto__":{}}'))&&invalid(s=>s.reviewState.constructor={}));
          t('Reject score overflow, best lower than latest, attempt zero',()=>[p=>p.latestScore.correct=7,p=>p.bestScore.correct=1,p=>p.attemptCount=0,p=>p.latestScore.total=7].every(change=>invalid(s=>{s.assessmentProgress[c.assessments[0].id]={latestScore:{correct:4,total:6},bestScore:{correct:5,total:6},attemptCount:1};change(s.assessmentProgress[c.assessments[0].id]);})));
          t('Reject invalid timestamps and completion evidence',()=>invalid(s=>s.updatedAt='tomorrow')&&invalid(s=>s.lessonProgress[c.lessons[0].id]={startedAt:s.updatedAt,contentConfirmedAt:null,completedAt:s.updatedAt}));
          t('Reject bad review state, log and notes',()=>invalid(s=>s.reviewState[c.vocabulary[0].id]=C.newReview(c.vocabulary[0].id))&&invalid(s=>s.activityLog=[{id:'e',occurredAt:s.updatedAt,localDate:'2026-12-01',type:'click',entityId:c.vocabulary[0].id}])&&invalid(s=>s.practiceNotes[c.lessons[0].id]={text:'x',rubric:[3,0,0,0],updatedAt:s.updatedAt}));
          t('Reject invalid JSON and five MiB overflow',()=>{let n=0;for(const raw of ['{',' '.repeat(C.MAX_BYTES+1)]){try{C.parseBackup(raw,c);}catch{n++;}}return n===2;});
          t('History cap with unique event IDs',()=>{let s=fresh();for(let i=0;i<5002;i++)C.addActivity(s,'freeReview',c.vocabulary[0].id,new Date(),String(i));return s.activityLog.length===5000&&s.historyTruncated&&s.activityLog[0].id==='2';});
          t('Storage failure keeps session export',()=>{const st=createStore(c,{getItem(){throw Error('blocked');},setItem(){throw Error('blocked');},removeItem(){}});return st.commit(s=>{s.settings.dailyMinutes=20;})&&!st.writable&&st.state.settings.dailyMinutes===20&&C.parseBackup(C.backup(st.state),c).settings.dailyMinutes===20;});
          t('Corruption preserved without implicit overwrite',()=>{let raw='{broken';const mem={getItem:k=>k===C.KEY?raw:null,setItem:(k,v)=>{if(k===C.KEY)raw=v;},removeItem(){}};const st=createStore(c,mem);st.commit(s=>{s.settings.dailyMinutes=20;});return raw==='{broken'&&st.damaged==='{broken'&&st.state.settings.dailyMinutes===20;});
          t('Revision mismatch blocks write, sync resumes',()=>{let raw=null;const mem={getItem:k=>k===C.KEY?raw:null,setItem:(k,v)=>{if(k===C.KEY)raw=v;},removeItem(){}};const a=createStore(c,mem),b=createStore(c,mem);a.commit(s=>{s.settings.dailyMinutes=20;});const old=raw;const ok=!b.commit(s=>{s.settings.dailyMinutes=60;})&&b.conflict&&raw===old;return ok&&b.sync()&&b.state.settings.dailyMinutes===20&&b.commit(s=>{s.settings.dailyMinutes=60;})&&b.state.revision===2;});
          t('Invalid import cannot mutate current storage',()=>{let raw=null;const mem={getItem:k=>k===C.KEY?raw:null,setItem:(k,v)=>{if(k===C.KEY)raw=v;},removeItem(){}};const st=createStore(c,mem);st.commit(s=>{s.settings.dailyMinutes=20;});const old=raw;return !st.commit(s=>{s.settings.dailyMinutes=100;})&&raw===old&&st.state.settings.dailyMinutes===20;});
          t('Search input HTML remains string in notes',()=>{const s=fresh();s.practiceNotes[c.lessons[0].id]={text:'<img src=x onerror=alert(1)>',rubric:[0,1,2,1],updatedAt:s.updatedAt};return C.validateState(s,c).practiceNotes[c.lessons[0].id].text.startsWith('<img');});
          t('Entire course completes with unique vocabulary and 24 weekly passes',()=>{const s=fresh();for(const l of c.lessons){s.lessonProgress[l.id]={startedAt:s.updatedAt,contentConfirmedAt:s.updatedAt,completedAt:null};C.recordAssessment(s,m.assessments.get(l.assessmentId),5,c);}for(const w of c.weeks)C.recordAssessment(s,m.assessments.get(w.assessmentId),8,c);return Object.values(s.lessonProgress).filter(p=>p.completedAt).length===72&&Object.keys(s.reviewState).length===631&&c.weeks.every(w=>C.pass(s.assessmentProgress[w.assessmentId].bestScore))&&C.validateState(s,c).activityLog.length===96;});
          t('Quota write failure warns and exports the in-memory update',()=>{const mem={getItem:()=>null,setItem(k){if(k===C.KEY)throw Error('quota')},removeItem(){}};const st=createStore(c,mem);return st.commit(s=>{s.settings.dailyMinutes=60;})&&!st.writable&&!!st.warning&&C.parseBackup(C.backup(st.state),c).settings.dailyMinutes===60;});
          t('Deleted external storage also blocks stale writes',()=>{let raw=JSON.stringify(fresh());const mem={getItem:()=>raw,setItem(k,v){if(k===C.KEY)raw=v},removeItem(){}};const st=createStore(c,mem);raw=null;return !st.commit(s=>{s.settings.dailyMinutes=20;})&&st.conflict&&raw===null;});
          t('Corrupt storage cannot replace another tab without checking original bytes',()=>{let raw='{bad';const mem={getItem:()=>raw,setItem(k,v){if(k===C.KEY)raw=v},removeItem(){}};const st=createStore(c,mem);raw=JSON.stringify(fresh());const before=raw;return !st.commit(()=>fresh(),{replace:true})&&st.conflict&&raw===before;});
          return out;
        }''')
        RESULTS.extend(tests)
        expect(all(t['status']=='PASS' for t in tests),json.dumps([t for t in tests if t['status']!='PASS']))
        return f'{len(tests)} domain assertions'
    check('Domain regression suite',domain_tests)
    check('file:// startup offline',lambda:expect(page.locator('h1').count()==1 and not errors))
    page.screenshot(path=str(OUT/'desktop.png'),full_page=True)
    def first_flow():
        page.get_by_role('link',name='Bắt đầu từ phát âm',exact=True).click()
        page.wait_for_function("!!ChineseApp.store.state.lessonProgress['w01-l01']")
        expect(js("!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt"))
        page.get_by_role('button',name='Tôi đã học nội dung',exact=True).click()
        page.get_by_role('link',name='Làm kiểm tra · 6 câu',exact=True).click()
        page.wait_for_selector('.quiz-question')
        expect(page.locator('.quiz-question').count()==6)
        return 'Opening does not complete; confirmation explicit; first quiz renders six questions.'
    check('First learning flow and confirmation',first_flow)
    def answer_quiz(correct_count):
        qs=js('ChineseApp.course.assessments.find(a=>a.id===ChineseApp.quiz.id).questions')
        for i,q in enumerate(qs):
            card=page.locator('#card-'+q['id'])
            if q['type']=='reorder':
                ids=q['acceptedTokenSequences'][0][:]
                if i>=correct_count:ids.reverse()
                for tid in ids:card.locator(f'[data-action="token-add"][data-id="{tid}"]').click()
            else:
                oid=q['correctOptionId'] if i<correct_count else next(o['id'] for o in q['options'] if o['id']!=q['correctOptionId'])
                card.locator(f'input[value="{oid}"]').check()
            card.get_by_role('button',name='Xác nhận câu này',exact=True).click()
            expect(card.locator('button[data-action="question-submit"]').is_disabled())
        page.get_by_role('button',name='Nộp và lưu kết quả',exact=True).click()
    def fail_flow():
        answer_quiz(4)
        expect(js("!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt && ChineseApp.store.state.assessmentProgress['w01-l01-quiz'].latestScore.correct===4"))
        expect(page.get_by_text('Cần ôn lại một chút',exact=True).is_visible())
    check('4/6 stays incomplete; answers lock after confirmation',fail_flow)
    def pass_flow():
        page.get_by_role('button',name='Làm lượt mới',exact=True).click();answer_quiz(5)
        expect(js("!!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt && Object.keys(ChineseApp.store.state.reviewState).length===8"))
        page.reload();expect(js("!!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt"))
        return '5/6 completes, eight words registered, reload persists.'
    check('5/6 completes and reload restores',pass_flow)
    def retry():
        # Reload deliberately starts a new, unsaved attempt.
        if page.get_by_role('button',name='Làm lượt mới',exact=True).count():page.get_by_role('button',name='Làm lượt mới',exact=True).click()
        answer_quiz(2)
        expect(js("ChineseApp.store.state.assessmentProgress['w01-l01-quiz'].bestScore.correct===5 && ChineseApp.store.state.assessmentProgress['w01-l01-quiz'].latestScore.correct===2 && Object.keys(ChineseApp.store.state.reviewState).length===8 && !!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt"))
    check('Retry preserves best and completed status without duplicate vocabulary',retry)
    def search():
        route('vocabulary')
        for query,word in [('xin chao','你好'),('ni hao','你好'),('你好','你好'),('lv','绿'),('lu:','绿'),('lǜ','绿')]:
            page.locator('#vocab-search').fill(query)
            expect(page.locator('#vocab-results .zh').filter(has_text=word).count()>0,query)
        page.locator('#vocab-search').fill('lu');expect(page.locator('#vocab-results .zh').filter(has_text='绿').count()==0)
        page.locator('#vocab-search').fill('<img src=x onerror=window.injected=1>');expect(js('window.injected===undefined'))
        expect(page.get_by_text('Chưa có kết quả phù hợp.',exact=False).is_visible())
        page.locator('#vocab-search').fill('');page.locator('#vocab-filter').select_option('learned');expect(page.locator('#vocab-results article').count()==8)
    check('Dictionary Chinese, pinyin, Vietnamese and ü variants; filters; safe search',search)
    def free_review():
        route('review');before=js('JSON.stringify(ChineseApp.store.state.reviewState)');logs=js('ChineseApp.store.state.activityLog.length')
        expect(page.locator('[data-action="review-start"]').is_disabled())
        page.get_by_role('button',name='Ôn tự do',exact=True).click()
        expect(page.get_by_role('button',name='Đã nhớ',exact=True).is_disabled())
        page.get_by_role('button',name='Lật thẻ',exact=True).focus();page.keyboard.press('Enter')
        expect(page.get_by_role('button',name='Đã nhớ',exact=True).is_enabled());page.get_by_role('button',name='Đã nhớ',exact=True).click()
        expect(js('JSON.stringify(ChineseApp.store.state.reviewState)')==before and js('ChineseApp.store.state.activityLog.length')==logs+1)
        page.get_by_role('button',name='Kết thúc lượt',exact=True).click()
    check('Empty due state; keyboard flip; free review leaves schedule unchanged',free_review)
    def scheduled_review():
        js("ChineseApp.store.commit(s=>{Object.values(s.reviewState).forEach(r=>r.dueAt=new Date(2026,0,1).toISOString())})")
        route('review');page.get_by_role('button',name='Ôn từ đến hạn',exact=True).click()
        ids=js('ChineseApp.reviewSession.ids');expect(len(ids)==len(set(ids))==8)
        vid=ids[0];page.get_by_role('button',name='Lật thẻ',exact=True).click();page.get_by_role('button',name='Chưa nhớ',exact=True).click()
        expect(js(f"ChineseApp.store.state.reviewState['{vid}'].lapseCount===1 && ChineseApp.store.state.reviewState['{vid}'].reviewCount===1 && ChineseApp.reviewSession.index===1"))
        page.get_by_role('button',name='Kết thúc lượt',exact=True).click()
    check('Scheduled review snapshot; forget updates once then advances',scheduled_review)
    def reorder_flow():
        route('quiz/w04-l01-quiz')
        q=js("ChineseApp.course.assessments.find(a=>a.id==='w04-l01-quiz').questions.find(q=>q.type==='reorder')")
        card=page.locator('#card-'+q['id'])
        first=q['acceptedTokenSequences'][0][0]
        card.locator(f'[data-action="token-add"][data-id="{first}"]').focus();page.keyboard.press('Enter')
        expect(js(f"ChineseApp.quiz.answers['{q['id']}'].length===1"))
        card.get_by_role('button',name='Hoàn tác',exact=True).click();expect(js(f"ChineseApp.quiz.answers['{q['id']}'].length===0"))
        for tid in q['acceptedTokenSequences'][0]:card.locator(f'[data-action="token-add"][data-id="{tid}"]').click()
        card.get_by_role('button',name='Xác nhận câu này',exact=True).click();expect(js(f"ChineseApp.quiz.submitted['{q['id']}']===true"))
    check('Keyboard sentence ordering, undo and ID grading',reorder_flow)
    def settings_notes():
        route('settings');page.locator('[name="dailyMinutes"]').select_option('20');page.get_by_role('button',name='Lưu cài đặt',exact=True).click();expect(js('ChineseApp.store.state.settings.dailyMinutes===20'))
        route('lesson/w01-l01/practice');note='<img src=x onerror=window.noteInjected=1> Tôi luyện chào hỏi.'
        page.locator('#practice-note').fill(note);page.get_by_role('button',name='Lưu phần tự luyện',exact=True).click();page.reload()
        expect(page.locator('#practice-note').input_value()==note and js('window.noteInjected===undefined'))
    check('Settings and notes persist; HTML-like notes remain text',settings_notes)
    backup=js('ChineseApp.Core.backup(ChineseApp.store.state)')
    def bad_import():
        route('settings');before=js('JSON.stringify(ChineseApp.store.state)')
        for payload in [b'{bad',json.dumps({'schemaVersion':9}).encode(),b' '*(5*1024*1024+1)]:
            page.locator('#import-file').set_input_files(dict(name='bad.json',mimeType='application/json',buffer=payload));page.wait_for_timeout(100)
            expect(js('JSON.stringify(ChineseApp.store.state)')==before)
    check('Invalid JSON, wrong version and oversized imports preserve state',bad_import)
    def backup_restore():
        with page.expect_download() as dl:page.get_by_role('button',name='Xuất bản sao JSON',exact=True).click()
        dl.value.save_as(str(OUT/'backup.json'));expect(json.loads((OUT/'backup.json').read_text(encoding='utf-8'))['format']=='zhBeginner.backup.v1')
        page.locator('#import-file').set_input_files(dict(name='restore.json',mimeType='application/json',buffer=backup.encode()));page.wait_for_selector('dialog[open]')
        page.keyboard.press('Escape');expect(not page.locator('dialog').is_visible())
        page.get_by_role('button',name='Đặt lại dữ liệu',exact=True).click()
        with page.expect_download():page.locator('#dialog-confirm').click()
        page.wait_for_function('Object.keys(ChineseApp.store.state.lessonProgress).length===0')
        expect(js('Object.keys(ChineseApp.store.state.lessonProgress).length===0'))
        route('settings');page.locator('#import-file').set_input_files(dict(name='restore.json',mimeType='application/json',buffer=backup.encode()));page.wait_for_selector('dialog[open]')
        with page.expect_download():page.locator('#dialog-confirm').click()
        page.wait_for_function("!!ChineseApp.store.state.lessonProgress['w01-l01']?.completedAt")
        expect(js("ChineseApp.store.state.settings.dailyMinutes===20 && !!ChineseApp.store.state.lessonProgress['w01-l01'].completedAt"))
    check('Export; cancel import/Escape; reset with backup; confirmed restore',backup_restore)
    def dialog_focus():
        btn=page.get_by_role('button',name='Đặt lại dữ liệu',exact=True)
        try:
            btn.click();expect(js("document.activeElement===document.querySelector('dialog button[value=cancel]')"),'Cancel not focused')
            page.keyboard.press('Shift+Tab');expect(js("document.querySelector('dialog').contains(document.activeElement)"),'Focus escaped dialog')
            page.keyboard.press('Escape');page.wait_for_timeout(70)
            expect(btn.evaluate('(b)=>b===document.activeElement'),'Opener focus not restored')
        finally:
            if page.locator('dialog[open]').count():page.keyboard.press('Escape');page.wait_for_timeout(70)
    check('Dialog focus containment, Escape and focus return',dialog_focus)
    def multitab():
        other=ctx.new_page();other.goto(url+'#settings')
        page.locator('[name="dailyMinutes"]').select_option('60');page.get_by_role('button',name='Lưu cài đặt',exact=True).click();other.wait_for_timeout(150)
        expect(other.evaluate('ChineseApp.store.conflict'))
        other.locator('[name="dailyMinutes"]').select_option('45');other.get_by_role('button',name='Lưu cài đặt',exact=True).click()
        expect(js('ChineseApp.store.state.settings.dailyMinutes===60'))
        other.get_by_role('button',name='Đồng bộ dữ liệu',exact=True).click();expect(other.evaluate('ChineseApp.store.state.settings.dailyMinutes===60 && !ChineseApp.store.conflict'))
        other.close()
    check('Two actual tabs detect stale state and sync',multitab)
    def nav_test():
        route('today');route('roadmap');page.go_back();expect(page.locator('h1').inner_text().startswith('Chào bạn'));page.go_forward();expect('lộ trình' in page.locator('h1').inner_text())
        route('unknown/route');expect(page.get_by_text('Đường dẫn này chưa đúng.',exact=True).is_visible())
    check('Browser Back/Forward and invalid route fallback',nav_test)
    def mobile_test():
        page.set_viewport_size(dict(width=360,height=800))
        for r in ['today','roadmap','vocabulary','lesson/w18-l03','quiz/w04-l01-quiz','review','progress','settings','unknown']:
            route(r)
            expect(js('document.documentElement.scrollWidth <= 360'),r+' horizontal overflow')
        route('today');page.locator('#toast').wait_for(state='hidden',timeout=6000);page.screenshot(path=str(OUT/'mobile.png'),full_page=True)
        return '360 px viewport across nine views; screenshot captured.'
    check('360 px responsive screens without document overflow',mobile_test)
    def all_lessons():
        for lid in js('ChineseApp.course.lessons.map(l=>l.id)'):
            route('lesson/'+lid)
            expect(page.locator('.dialog-line').count()>=4,lid)
            expect(page.locator('#practice-form').count()==1,lid)
        return 'All 72 lessons rendered in Chrome; every lesson contains dialogue and practice.'
    check('Render every lesson',all_lessons)
    def fallback_test(kind):
        c=browser.new_context(offline=True,timezone_id='Asia/Ho_Chi_Minh');q=c.new_page();errs=[];q.on('pageerror',lambda e:errs.append(str(e)))
        if kind=='blocked':q.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new DOMException('blocked','SecurityError')}});Object.defineProperty(window,'speechSynthesis',{value:undefined});")
        else:q.add_init_script("localStorage.setItem('zhBeginner.state.v1','{damaged');")
        q.goto(url+'#lesson/w01-l01')
        expect(not errs)
        if kind=='blocked':
            expect('phiên này' in q.locator('#storage-notice').inner_text());expect(q.locator('[data-action="speak"]:enabled').count()==0)
            q.get_by_role('button',name='Tôi đã học nội dung',exact=True).click();expect(q.evaluate("!!ChineseApp.store.state.lessonProgress['w01-l01'].contentConfirmedAt"))
        else:expect(q.evaluate("localStorage.getItem('zhBeginner.state.v1')==='{damaged' && ChineseApp.store.damaged==='{damaged'"))
        with q.expect_download():q.locator('#storage-notice [data-action="export"]').click()
        c.close()
    check('Actual blocked storage and absent speech API remain usable/exportable',lambda:fallback_test('blocked'))
    check('Actual damaged persisted storage is not overwritten; export works',lambda:fallback_test('damaged'))
    def no_voices():
        c=browser.new_context(offline=True);q=c.new_page();q.add_init_script("Object.defineProperty(window,'speechSynthesis',{value:{getVoices(){return [{lang:'en-US',name:'English',voiceURI:'en'}]},cancel(){},addEventListener(){}}})");q.goto(url+'#lesson/w01-l01');expect(q.locator('[data-action="speak"]:enabled').count()==0);expect('Chưa có giọng tiếng Trung' in q.locator('[data-audio-note]').first.inner_text());c.close()
    check('English-only voice list cannot read Chinese',no_voices)
    def late_voice():
        c=browser.new_context(offline=True);q=c.new_page();q.add_init_script("window.voiceCallback=null;window.testVoices=[];Object.defineProperty(window,'speechSynthesis',{value:{getVoices(){return window.testVoices},cancel(){},addEventListener(t,f){window.voiceCallback=f}}})");q.goto(url+'#lesson/w01-l01');expect(q.locator('[data-action="speak"]:enabled').count()==0);q.evaluate("window.testVoices=[{lang:'zh-CN',name:'Chinese',voiceURI:'zh',localService:true}];window.voiceCallback()");expect(q.locator('[data-action="speak"]:enabled').count()>0);c.close()
    check('Late Chinese voice arrival enables listen buttons',late_voice)
    def audio_contract():
        c=browser.new_context(offline=True);q=c.new_page();q.add_init_script("window.spoken=[];window.cancels=0;window.SpeechSynthesisUtterance=function(t){this.text=t};Object.defineProperty(window,'speechSynthesis',{value:{getVoices(){return [{lang:'en-US',name:'English',voiceURI:'en',localService:true},{lang:'zh-TW',name:'Taiwan',voiceURI:'tw',localService:true},{lang:'zh-CN',name:'Mandarin',voiceURI:'cn',localService:true}]},cancel(){window.cancels++},speak(u){window.spoken.push({text:u.text,lang:u.lang,rate:u.rate,voice:u.voice.voiceURI})},addEventListener(){}}})")
        q.goto(url+'#lesson/w01-l01');expect(q.evaluate('window.spoken.length===0'),'Autoplay was triggered')
        q.locator('[data-action="speak"]').first.click();expect(q.evaluate("window.spoken[0].lang==='zh-CN'&&window.spoken[0].voice==='cn'&&window.spoken[0].text==='你好'&&window.spoken[0].rate===.75"),'Voice, Hanzi payload or slow rate mismatch')
        q.locator('[data-setting="speechRate"]').select_option('1');q.locator('[data-action="speak"]').first.click();expect(q.evaluate('window.spoken[1].rate===1'))
        before=q.evaluate('window.cancels');q.get_by_role('button',name='Dừng nghe',exact=True).click();expect(q.evaluate('window.cancels')==before+1);c.close()
        return 'Mocked provider: no autoplay; zh-CN preference; Hanzi payload; slow/normal; cancel.'
    check('Speech provider contract and controls',audio_contract)
    def distant_continue():
        route('lesson/w18-l03');route('today');expect('TUẦN 18' in page.locator('.hero .badge').inner_text());expect(page.locator('.hero h2').inner_text()=='Kể và so sánh')
    check('Continue a distant lesson shows its actual week and title',distant_continue)
    def dst_calendar():
        c=browser.new_context(timezone_id='America/New_York',offline=True);q=c.new_page();q.goto(url)
        expect(q.evaluate("(()=>{const C=ChineseApp.Core,a=new Date(2026,2,8),b=new Date(C.nextDay(a));return b.getDate()===9&&b.getHours()===0&&(b-a)===23*3600000})()"))
        expect(q.evaluate("(()=>{const C=ChineseApp.Core,a=new Date(2026,10,1),b=new Date(C.nextDay(a));return b.getDate()===2&&b.getHours()===0&&(b-a)===25*3600000})()"));c.close()
    check('Local calendar addition across 23-hour and 25-hour days',dst_calendar)
    def final_course():
        c=browser.new_context(offline=True);q=c.new_page();q.goto(url)
        expect(q.evaluate("(()=>{const {Core:C,course:c,store}=ChineseApp;return store.commit(s=>{for(const l of c.lessons){s.lessonProgress[l.id]={startedAt:s.updatedAt,contentConfirmedAt:s.updatedAt,completedAt:null};C.recordAssessment(s,c.assessments.find(a=>a.id===l.assessmentId),5,c);}for(const w of c.weeks)C.recordAssessment(s,c.assessments.find(a=>a.id===w.assessmentId),8,c)})})()"))
        q.evaluate('location.hash="today"');q.wait_for_selector('.course-done');expect(q.get_by_text('Bạn đã đi hết 24 tuần.',exact=True).is_visible());c.close()
    check('Final course screen after all lessons and weekly tests pass',final_course)
    check('No runtime page errors in interaction suite',lambda:expect(not errors,str(errors)))
    check('No external network requests in offline file application',lambda:expect(all(r.startswith(('file:','blob:','data:')) for r in requests),str(requests)))
    ctx.close();browser.close()

(OUT/'results.json').write_text(json.dumps(RESULTS,ensure_ascii=False,indent=2),encoding='utf-8')
print(f"{sum(x['status']=='PASS' for x in RESULTS)}/{len(RESULTS)} passed")
sys.exit(1 if any(x['status']=='FAIL' for x in RESULTS) else 0)
