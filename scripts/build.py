"""Tái tạo index.html và bản kiểm kê; chỉ dùng thư viện chuẩn Python."""
from pathlib import Path
import json, sys, re
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from course import RAW, WEEKS, READINGS

def triple(line):
    z, p, v = line.split('|')
    return dict(hanzi=z, pinyin=p, meaningVi=v)

def build_course():
    c = dict(id='tieng-trung-moi-ngay', contentVersion='1.0.0', title='Tiếng Trung Mỗi Ngày', locale='vi', weeks=[], lessons=[], vocabulary=[], assessments=[])
    vocab = {}
    blocks = [s.strip().splitlines() for s in RAW.strip().split('---')]
    for n, rows in enumerate(blocks, 1):
        week = (n - 1) // 3 + 1
        lid = f'w{week:02}-l{(n-1)%3+1:02}'
        dialog = [dict(id=f'{lid}-d{i+1}', speaker=('A' if i%2==0 else 'B'), **triple(s)) for i,s in enumerate(rows[3:-1])]
        ids = []
        for row in rows[1].split(';'):
            v = triple(row)
            if v['hanzi'] not in vocab:
                vid = 'v-' + '-'.join(f'{ord(ch):x}' for ch in v['hanzi'])
                examples = [dict(id=f'{vid}-ex', **{k: s[k] for k in ['hanzi','pinyin','meaningVi']}) for s in dialog if v['hanzi'] in s['hanzi']]
                # Pattern entry 一边…一边… is illustrated by the two occurrences.
                if not examples and '…' in v['hanzi']:
                    examples = [dict(id=f'{vid}-ex', **{k:s[k] for k in ['hanzi','pinyin','meaningVi']}) for s in dialog if s['hanzi'].count(v['hanzi'].split('…')[0]) >= 2]
                assert examples, (lid, v['hanzi'], 'missing contextual example')
                vocab[v['hanzi']] = dict(id=vid, **v, tags=[f'tuan-{week:02}'], introducedInLessonId=lid, examples=examples[:1])
            ids.append(vocab[v['hanzi']]['id'])
        objectives = [f'Vận dụng: {rows[0].lower()}.', WEEKS[week-1][1]]
        paras = [p.strip() for p in re.split(r'(?<=\.) ', rows[2]) if p.strip()]
        lesson = dict(id=lid, weekId=f'w{week:02}', order=n, title=rows[0], objectives=objectives, prerequisites=[c['lessons'][-1]['id']] if n>1 else [], estimatedMinutes=45,
            sections=[dict(id=f'{lid}-overview', title='Bức tranh chung', text=' '.join(paras[:2])), dict(id=f'{lid}-knowledge', title='Hiểu và dùng', text=' '.join(paras[2:]) or rows[2])],
            vocabularyIds=ids, grammarPoints=[dict(id=f'{lid}-g', title='Mẫu câu và cách dùng', explanationVi=rows[2], examples=dialog[:2], commonMistake='Đọc đúng nghĩa trong tình huống. Đối chiếu điểm dễ nhầm trong phần giải thích trước khi thay thông tin.')], dialogue=dialog,
            practiceTasks=[dict(id=f'{lid}-practice', promptVi=rows[-1], hints=['Đọc hoặc nghe từng lượt, rồi che pinyin và bản dịch để thử lại.', 'Thay ít nhất hai chi tiết bằng thông tin thật hoặc giả định nhất quán.', 'Tự nói hoặc dùng công cụ ghi âm riêng; đối chiếu câu mẫu và ghi chỗ cần ôn.'])],
            assessmentId=lid+'-quiz', selfAssessment=['Tôi hiểu và dùng được các từ chính trong tình huống của bài.', 'Tôi tạo được câu mới theo mẫu, không chỉ đọc lại bản dịch.', 'Tôi nhận ra ít nhất một điểm dễ nhầm và giải thích được cách sửa.', 'Tôi tự nói/viết đủ yêu cầu và biết phần cần luyện thêm.'])
        if n in READINGS:
            z,p,v = READINGS[n]
            lesson['reading'] = dict(id=lid+'-reading', hanzi=z, pinyin=p, meaningVi=v)
        c['lessons'].append(lesson)
    c['vocabulary'] = list(vocab.values())
    byid = {v['id']:v for v in c['vocabulary']}
    # Chú giải tại chỗ những mục sẽ được giới thiệu chính thức ở bài sau.
    for lesson in c['lessons']:
        text = ''.join(d['hanzi'] for d in lesson['dialogue'])
        future = [v for v in c['vocabulary'] if next(l['order'] for l in c['lessons'] if l['id']==v['introducedInLessonId'])>lesson['order'] and v['hanzi'] in text]
        lesson['glossary'] = [{k:v[k] for k in ['id','hanzi','pinyin','meaningVi']} for v in sorted(future, key=lambda v:-len(v['hanzi'])) if len(v['hanzi'])>1]
        terms=[byid[i] for i in lesson['vocabularyIds']]
        qs=[]
        def choice(kind, prompt, stimulus, correct, distractors, explanation, refs):
            qid=lesson['id']+f'-q{len(qs)+1:02}'
            labels=list(dict.fromkeys([correct]+distractors))[:4]
            assert len(labels)>=2
            qs.append(dict(id=qid, type=kind, promptVi=prompt, stimulus=stimulus, options=[dict(id=qid+f'-o{i+1}',label=x) for i,x in enumerate(labels)],correctOptionId=qid+'-o1', explanationVi=explanation, relatedVocabularyIds=refs))
        for i, mode in enumerate(['meaning','pinyin','reverse']):
            v=terms[i%len(terms)]
            field='pinyin' if mode=='pinyin' else ('hanzi' if mode=='reverse' else 'meaningVi')
            stimulus={'meaningVi':v['meaningVi']} if mode=='reverse' else {'hanzi':v['hanzi']}
            prompt={'meaning':'Chọn nghĩa đúng trong bài.','pinyin':'Chọn pinyin thanh gốc đúng.','reverse':'Chọn từ phù hợp với nghĩa tiếng Việt.'}[mode]
            explanation=f"{v['hanzi']} ({v['pinyin']}) nghĩa là {v['meaningVi']}. Ví dụ: {v['examples'][0]['hanzi']} — {v['examples'][0]['meaningVi']}"
            choice('multipleChoice',prompt,stimulus,v[field],[x[field] for x in terms if x['id']!=v['id']],explanation,[v['id']])
        v=terms[min(3,len(terms)-1)]
        example=next((d for d in lesson['dialogue'] if v['hanzi'] in d['hanzi']), v['examples'][0])
        if lesson['order']<=2:
            choice('multipleChoice','Chọn cách đọc đúng của cụm này.',{'hanzi':example['hanzi']},example['pinyin'],[d['pinyin'] for d in lesson['dialogue'] if d['pinyin']!=example['pinyin']],f"Đọc: {example['pinyin']}. {lesson['sections'][1]['text']}",[v['id']])
        else:
            choice('fillBlank','Điền đúng từ theo nghĩa câu đã cho.',dict(hanzi=example['hanzi'].replace(v['hanzi'],'____',1),meaningVi=example['meaningVi']),v['hanzi'],[x['hanzi'] for x in terms if x['id']!=v['id']],f"Câu đầy đủ: {example['hanzi']} ({example['pinyin']}). {v['hanzi']} mang nghĩa {v['meaningVi']}. {lesson['sections'][1]['text']}",[v['id']])
        if lesson['order']<=2:
            v=terms[-1]
            choice('multipleChoice','Cụm này có nghĩa gì?',{'hanzi':v['hanzi'],'pinyin':v['pinyin']},v['meaningVi'],[x['meaningVi'] for x in terms if x['id']!=v['id']],f"{v['hanzi']}: {v['meaningVi']}. {lesson['sections'][0]['text']}",[v['id']])
        else:
            sentence=min((d for d in lesson['dialogue'] if len(d['hanzi'])>=5),key=lambda d:len(d['hanzi']))
            known=sorted([v['hanzi'] for v in c['vocabulary'] if '…' not in v['hanzi']],key=len,reverse=True)
            parts=[]; z=re.sub('[，。？！、：；“”‘’（）「」]', '', sentence['hanzi'])
            while z:
                t=next((k for k in known if z.startswith(k)),z[0]); parts.append(t); z=z[len(t):]
            if len(parts)<2:
                parts=list(sentence['hanzi'].rstrip('。？！'))
            qid=lesson['id']+'-q05'
            qs.append(dict(id=qid,type='reorder',promptVi='Xếp theo câu mẫu có thứ tự ý và pinyin dưới đây (bỏ dấu câu).',stimulus=dict(pinyin=sentence['pinyin'],meaningVi=sentence['meaningVi']), tokens=[dict(id=qid+f'-t{i+1}',label=x) for i,x in enumerate(parts)],acceptedTokenSequences=[[qid+f'-t{i+1}' for i in range(len(parts))]],explanationVi=f"Câu mẫu: {sentence['hanzi']} — {sentence['meaningVi']}. Thứ tự mảnh ghép theo câu mẫu; hai mảnh cùng chữ được phép đổi ID. {lesson['sections'][0]['text']}",relatedVocabularyIds=lesson['vocabularyIds'][:2]))
        s=lesson['dialogue'][-1]
        choice('multipleChoice','Đọc cả lượt thoại và chọn thông điệp đúng.',dict(hanzi=s['hanzi'],pinyin=s['pinyin']),s['meaningVi'],[d['meaningVi'] for d in lesson['dialogue'][:-1]],f"{s['hanzi']} — {s['meaningVi']}. Đọc đủ cả lượt, chú ý từ chỉ người, số lượng và phủ định, không chọn chỉ vì thấy một từ quen.",lesson['vocabularyIds'][-2:])
        c['assessments'].append(dict(id=lesson['assessmentId'],kind='lesson',ownerId=lesson['id'],questions=qs))
    for w,(title,goal) in enumerate(WEEKS,1):
        wid=f'w{w:02}'; ls=c['lessons'][(w-1)*3:w*3]
        aid=wid+'-test'; qs=[]
        # Bài tuần: câu hỏi ngữ cảnh/tra cứu mới, không chép nguyên quiz bài.
        for j in range(10):
            l=ls[j%3]; d=l['dialogue'][(j//3)%len(l['dialogue'])]
            words=[byid[i] for i in l['vocabularyIds']]
            candidates=[v for v in words if v['hanzi'] in d['hanzi']]
            if not candidates:
                d=next(line for line in l['dialogue'] if any(v['hanzi'] in line['hanzi'] for v in words))
                candidates=[v for v in words if v['hanzi'] in d['hanzi']]
            v=candidates[(j//3)%len(candidates)]
            qid=aid+f'-q{j+1:02}'
            if j%2==0:
                label=v['meaningVi']; others=[x['meaningVi'] for x in words if x['id']!=v['id']]
                prompt=f"Trong lượt thoại, “{v['hanzi']}” được hiểu là gì?"
            else:
                label=v['hanzi']; others=[x['hanzi'] for x in words if x['id']!=v['id']]
                prompt=f"Tìm trong lượt thoại từ/cụm diễn đạt: {v['meaningVi']}."
            labels=list(dict.fromkeys([label]+others))[:4]
            qs.append(dict(id=qid,type='multipleChoice',promptVi=prompt,stimulus={k:d[k] for k in ['hanzi','pinyin']},options=[dict(id=qid+f'-o{k}',label=x) for k,x in enumerate(labels)],correctOptionId=qid+'-o0',explanationVi=f"Trong ngữ cảnh này, {v['hanzi']} ({v['pinyin']}) = {v['meaningVi']}. Cả lượt: {d['meaningVi']}. Hãy đối chiếu nghĩa trong câu, không chỉ nhận mặt chữ.",relatedVocabularyIds=[v['id']]))
        c['assessments'].append(dict(id=aid,kind='week',ownerId=wid,questions=qs))
        c['weeks'].append(dict(id=wid,order=w,title=title,goals=[goal],lessonIds=[l['id'] for l in ls],assessmentId=aid))
    return c

def main():
    c=build_course()
    shell=(ROOT/'src/shell.html').read_text(encoding='utf-8')
    content=json.dumps(c,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    html=shell.replace('/*__STYLE__*/',(ROOT/'src/style.css').read_text(encoding='utf-8')).replace('/*__CORE__*/',(ROOT/'src/core.js').read_text(encoding='utf-8')).replace('/*__APP__*/',(ROOT/'src/app.js').read_text(encoding='utf-8')).replace('__COURSE_JSON__',content)
    (ROOT/'index.html').write_text(html,encoding='utf-8')
    audit=['# Kiểm kê học liệu','',f"Phiên bản {c['contentVersion']}. Học liệu tự biên soạn, không sao chép giáo trình.",'',f"24 tuần, 72 bài, **{len(c['vocabulary'])} mục từ duy nhất**, 432 câu theo bài, 240 câu theo tuần; tổng 672 câu.",'','| Tuần | Chủ đề | Bài | Từ mới duy nhất | Câu bài / tuần |','| --- | --- | --- | --- | --- |']
    for w in c['weeks']:
        count=sum(1 for v in c['vocabulary'] if v['introducedInLessonId'] in w['lessonIds'])
        audit.append(f"| {w['order']:02} | {w['title']} | {', '.join(w['lessonIds'])} | {count} | 18 / 10 |")
    audit+=['','## Quy ước và rà soát','', 'ID từ được tạo từ mã Unicode của chữ Hán; cùng mục từ tái dùng ID. Các mẫu như 买了, 做了 và 一边…一边… được ghi rõ là cụm/mẫu giảng dạy, không coi là chữ đơn mới. Số đếm trên là mục từ/cụm theo ID, không phải số chữ Hán hay chứng nhận vốn từ chủ động.', '', 'Pinyin giữ thanh gốc của 一/不 và 你好; cách đọc biến điệu giải thích ở tuần 2. Thanh nhẹ viết không dấu; âm ü sau j/q/x ghi đúng chính tả u. Chữ giản thể, bản dịch theo ngữ cảnh. Tên 安/林/王/李 là tên riêng mẫu; địa danh thêm tại bài trải nghiệm. Từ được giới thiệu sớm trong hội thoại có bảng chú giải tại chỗ và chú thích trong hướng dẫn vận dụng. Bài đầu dùng nhận diện và đọc cụm, bài xếp câu bắt đầu sau đó.', '', 'Bài 54 có đoạn đọc 100–150 chữ; bài 71 có văn bản thông báo cuối khóa. Tuần 22 có bản đọc thay thế và không gọi kết quả đọc là điểm nghe. Nói/viết dùng rubric tự đánh giá 0/1/2, không chấm tự động. Câu xếp từ yêu cầu theo câu mẫu có pinyin để hạn chế nhiều trật tự tự nhiên cùng đúng; bộ chấm vẫn hỗ trợ nhiều chuỗi hợp lệ và token cùng chữ.', '', 'Bộ câu hỏi được tạo theo quy tắc từ dữ liệu bài đã biên soạn; mỗi bài có 6 câu, tuần có 10 câu ngữ cảnh với cách hỏi khác. Đây là luyện nhận diện có hướng dẫn, chưa phải bộ đo năng lực giao tiếp chuẩn hóa. Đáp án và giải thích phải được đọc cùng ngữ cảnh.', '', '## Giới hạn còn lại','', 'Nội dung đã được tác giả rà soát trong quá trình biên soạn toàn bộ 72 bài và kiểm tra cấu trúc bằng script. Chưa có thẩm định độc lập bởi giáo viên tiếng Trung; không coi validator là kiểm chứng chất lượng ngôn ngữ. Một số bài tổng ôn vẫn có vài từ tổ chức học tập mới; tuần 24 chủ yếu tái dùng từ cũ. Giọng tổng hợp tùy thiết bị, không cung cấp âm thanh người bản ngữ hoặc chấm phát âm. Không gắn với phiên bản HSK hay cam kết thông thạo.', '', '## Manifest để rà soát từng bài','']
    for l in c['lessons']:
        audit.append(f"- {l['id']}: {l['title']} — {len(l['vocabularyIds'])} mục dùng trong bài, {len(l['dialogue'])} lượt, 6 câu quiz, hướng dẫn vận dụng và 4 tiêu chí tự đánh giá.")
    (ROOT/'CONTENT_AUDIT.md').write_text('\n'.join(audit)+'\n',encoding='utf-8')
    print(json.dumps(dict(weeks=len(c['weeks']),lessons=len(c['lessons']),vocabulary=len(c['vocabulary']),questions=sum(len(a['questions']) for a in c['assessments'])),ensure_ascii=True))

if __name__=='__main__': main()
