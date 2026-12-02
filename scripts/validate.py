"""Kiểm kê HTML bàn giao bằng Python chuẩn, không cần cài gói."""
from pathlib import Path
import json, re, collections, sys
ROOT=Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding='utf-8')
html=(ROOT/'index.html').read_text(encoding='utf-8')
match=re.search(r'<script type="application/json" id="course-data">(.*?)</script>',html,re.S)
assert match, 'Thiếu dữ liệu nhúng'
c=json.loads(match.group(1)); all_ids=set(); maps={}
def unique(items):
    for x in items:
        assert x['id'] not in all_ids, f"ID trùng: {x['id']}"
        all_ids.add(x['id'])
for field in ['weeks','lessons','vocabulary','assessments']:
    unique(c[field]);maps[field]={x['id']:x for x in c[field]}
assert len(c['weeks'])==24 and len(c['lessons'])==72
assert 500<=len(c['vocabulary'])<=700
assert len({v['hanzi'] for v in c['vocabulary']})==len(c['vocabulary'])
for w in c['weeks']:
    assert len(w['lessonIds'])==len(set(w['lessonIds']))==3
    assert all(maps['lessons'][lid]['weekId']==w['id'] for lid in w['lessonIds'])
    assert maps['assessments'][w['assessmentId']]['ownerId']==w['id']
for l in c['lessons']:
    assert all(l[k] for k in ['title','objectives','sections','vocabularyIds','grammarPoints','dialogue','practiceTasks','selfAssessment'])
    assert len(l['dialogue'])>=4 and len(l['selfAssessment'])==4
    assert all(vid in maps['vocabulary'] for vid in l['vocabularyIds'])
    assert all(maps['lessons'][pid]['order']<l['order'] for pid in l['prerequisites'])
    for field in ['sections','grammarPoints','dialogue','practiceTasks']:unique(l[field])
    assert maps['assessments'][l['assessmentId']]['ownerId']==l['id']
    for d in l['dialogue']:assert all(d[k] for k in ['hanzi','pinyin','meaningVi'])
for v in c['vocabulary']:
    assert v['introducedInLessonId'] in maps['lessons']
    assert all(v[k] for k in ['hanzi','pinyin','meaningVi','examples'])
    unique(v['examples'])
    for e in v['examples']:assert all(e[k] for k in ['hanzi','pinyin','meaningVi'])
for a in c['assessments']:
    assert len(a['questions'])==(6 if a['kind']=='lesson' else 10)
    unique(a['questions'])
    for q in a['questions']:
        assert q['promptVi'] and q['explanationVi'] and q['stimulus']
        assert all(vid in maps['vocabulary'] for vid in q['relatedVocabularyIds'])
        max_lesson=maps['lessons'][a['ownerId']]['order'] if a['kind']=='lesson' else maps['weeks'][a['ownerId']]['order']*3
        assert all(maps['lessons'][maps['vocabulary'][vid]['introducedInLessonId']]['order']<=max_lesson for vid in q['relatedVocabularyIds'])
        if q['type']=='reorder':
            unique(q['tokens']);ids={t['id'] for t in q['tokens']}
            assert all(len(seq)==len(ids) and set(seq)==ids for seq in q['acceptedTokenSequences'])
        else:
            unique(q['options']);assert q['correctOptionId'] in {o['id'] for o in q['options']}
            assert len({o['label'] for o in q['options']})==len(q['options'])
        if a['kind']=='week':assert maps['vocabulary'][q['relatedVocabularyIds'][0]]['hanzi'] in q['stimulus']['hanzi']
assert not re.search(r'<(?:script|link)[^>]+(?:src|href)=["\'](?:https?:)?//',html,re.I), 'Có tài nguyên mạng'
assert not re.search(r'\b(?:fetch\s*\(|eval\s*\(|serviceWorker|import\s*\()',html), 'Có phụ thuộc bị cấm'
assert '<html lang="vi">' in html and 'lang="zh-CN"' in html
types=collections.Counter(q['type'] for a in c['assessments'] for q in a['questions'])
assert all(t in types for t in ['multipleChoice','fillBlank','reorder'])
reading_chars=len(re.findall('[\u4e00-\u9fff]',c['lessons'][53]['reading']['hanzi']))
assert 100<=reading_chars<=150
print(f"PASS: {len(c['weeks'])} tuần; {len(c['lessons'])} bài; {len(c['vocabulary'])} mục duy nhất; {sum(types.values())} câu.")
print('PASS: ID, tham chiếu, trường, thứ tự học, đáp án, ví dụ, tài nguyên độc lập.')
print(f'Loại câu: {dict(types)}. Đoạn đọc bài 54: {reading_chars} chữ Hán.')
