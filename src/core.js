'use strict';
/* Pure domain logic: content checks, grading, calendar, search and state validation. */
const Core = (() => {
  const KEY='zhBeginner.state.v1', MAX_BYTES=5*1024*1024;
  const intervals=[1,3,7,14,30];
  const localDate=(d=new Date())=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
  const nextDay=(d,days=1)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+days).toISOString();
  const stamp=()=>new Date().toISOString();
  const uid=()=>globalThis.crypto?.randomUUID?.() || `e-${Date.now()}-${Math.random().toString(36).slice(2)}`;
  const clone=x=>JSON.parse(JSON.stringify(x));
  const vi=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d');
  const py=s=>s.toLowerCase().replace(/u:/g,'ü').replace(/v/g,'ü').normalize('NFD').replace(/u\u0308/g,'ü').replace(/[\u0300-\u036f]/g,'').replace(/\s+/g,' ').trim();
  const pass=s=>!!s && s.correct/s.total>=.8;
  const grade=(q,answer)=>{
    if(q.type!=='reorder') return answer===q.correctOptionId;
    if(!Array.isArray(answer)||answer.length!==q.tokens.length||new Set(answer).size!==q.tokens.length) return false;
    const labels=new Map(q.tokens.map(t=>[t.id,t.label]));
    if(answer.some(id=>!labels.has(id))) return false;
    return q.acceptedTokenSequences.some(seq=>seq.length===answer.length&&seq.every((id,i)=>labels.get(id)===labels.get(answer[i])));
  };
  const review=(r,remembered,now=new Date())=>({...r,stage:remembered?Math.min(5,r.stage+1):0,dueAt:remembered?nextDay(now,intervals[Math.min(r.stage,4)]):new Date(now.getTime()+600000).toISOString(),lastReviewedAt:now.toISOString(),reviewCount:r.reviewCount+1,lapseCount:r.lapseCount+(remembered?0:1)});
  const newReview=(id,now=new Date(),isDifficult=false)=>({vocabularyId:id,stage:0,dueAt:nextDay(now),lastReviewedAt:null,reviewCount:0,lapseCount:0,isDifficult});
  const due=(s,now=new Date())=>Object.values(s.reviewState).filter(r=>Date.parse(r.dueAt)<=now.getTime()).sort((a,b)=>Date.parse(a.dueAt)-Date.parse(b.dueAt)).map(r=>r.vocabularyId);
  const streak=(logs,now=new Date())=>{
    const dates=new Set(logs.map(e=>e.localDate)); let d=new Date(now.getFullYear(),now.getMonth(),now.getDate()),n=0;
    if(!dates.has(localDate(d)))d.setDate(d.getDate()-1);
    while(dates.has(localDate(d))){n++;d.setDate(d.getDate()-1);}return n;
  };
  const defaults=(course,now=new Date())=>({schemaVersion:1,contentVersion:course.contentVersion,revision:0,settings:{dailyMinutes:45,startDate:localDate(now),showPinyin:true,showMeaning:true,chineseFontSize:34,selectedVoiceKey:'',speechRate:.75},navigation:{lastLessonId:null,lastSectionId:null},lessonProgress:{},assessmentProgress:{},reviewState:{},difficultVocabularyIds:[],practiceNotes:{},activityLog:[],historyTruncated:false,updatedAt:now.toISOString()});
  const addActivity=(s,type,entityId,now=new Date(),id=uid())=>{
    if(s.activityLog.some(e=>e.id===id))return;
    s.activityLog.push({id,occurredAt:now.toISOString(),localDate:localDate(now),type,entityId});
    if(s.activityLog.length>5000){s.activityLog=s.activityLog.slice(-5000);s.historyTruncated=true;}
  };
  const complete=(s,l,now=new Date())=>{
    const p=s.lessonProgress[l.id];if(!p||p.completedAt||!p.contentConfirmedAt||!pass(s.assessmentProgress[l.assessmentId]?.bestScore))return false;
    p.completedAt=now.toISOString();
    l.vocabularyIds.forEach(id=>{if(!s.reviewState[id])s.reviewState[id]=newReview(id,now,s.difficultVocabularyIds.includes(id));});return true;
  };
  const recordAssessment=(s,a,correct,course,now=new Date(),attemptId=uid())=>{
    if(s.activityLog.some(e=>e.id===attemptId))return;
    const score={correct,total:a.questions.length};const old=s.assessmentProgress[a.id];
    s.assessmentProgress[a.id]={latestScore:score,bestScore:!old||correct>old.bestScore.correct?score:old.bestScore,attemptCount:(old?.attemptCount||0)+1};
    addActivity(s,'assessment',a.id,now,attemptId);
    if(a.kind==='lesson')complete(s,course.lessons.find(l=>l.id===a.ownerId),now);
  };
  const maps=c=>({lessons:new Map(c.lessons.map(x=>[x.id,x])),weeks:new Map(c.weeks.map(x=>[x.id,x])),vocabulary:new Map(c.vocabulary.map(x=>[x.id,x])),assessments:new Map(c.assessments.map(x=>[x.id,x]))});
  const validateCourse=c=>{
    const errors=[], ids=new Set(); const check=(v,m)=>{if(!v)errors.push(m);};
    const unique=(list,name)=>list.forEach(x=>{check(typeof x.id==='string'&&!ids.has(x.id),`ID trùng/thiếu: ${name} ${x.id}`);ids.add(x.id);});
    ['weeks','lessons','vocabulary','assessments'].forEach(k=>unique(c[k],k));const m=maps(c);
    check(c.weeks.length===24,'Cần 24 tuần');check(c.lessons.length===72,'Cần 72 bài');check(c.vocabulary.length>=500&&c.vocabulary.length<=700,'Mục tiêu 500–700 từ');
    const lex=new Set();c.vocabulary.forEach(v=>{check(!lex.has(v.hanzi),`Từ trùng ${v.hanzi}`);lex.add(v.hanzi);check(v.hanzi&&v.pinyin&&v.meaningVi&&v.examples.length&&m.lessons.has(v.introducedInLessonId),`Thiếu trường từ ${v.id}`);v.examples.forEach(e=>{unique([e],'example');check(e.hanzi&&e.pinyin&&e.meaningVi,`Ví dụ ${e.id}`);});});
    c.weeks.forEach(w=>{check(w.lessonIds.length===3&&new Set(w.lessonIds).size===3,`Tuần ${w.id}`);w.lessonIds.forEach(id=>check(m.lessons.get(id)?.weekId===w.id,`Bài tuần ${id}`));check(m.assessments.get(w.assessmentId)?.questions.length===10,`Đề tuần ${w.id}`);});
    c.lessons.forEach(l=>{check(l.title&&l.objectives.length&&l.sections.length>=2&&l.grammarPoints.length&&l.dialogue.length>=4&&l.practiceTasks.length&&l.selfAssessment.length,`Thiếu nội dung ${l.id}`);check(m.weeks.has(l.weekId),`Tuần ${l.weekId}`);l.prerequisites.forEach(id=>check(m.lessons.has(id),`Tiên quyết ${id}`));l.vocabularyIds.forEach(id=>check(m.vocabulary.has(id),`Từ ${id}`));check(m.assessments.get(l.assessmentId)?.questions.length>=6,`Quiz ${l.id}`);l.dialogue.forEach(d=>check(d.hanzi&&d.pinyin&&d.meaningVi,`Thoại ${d.id}`));});
    c.assessments.forEach(a=>{const owner=a.kind==='lesson'?m.lessons.get(a.ownerId):m.weeks.get(a.ownerId);check(owner?.assessmentId===a.id,`Chủ đề ${a.id}`);a.questions.forEach(q=>{unique([q],'question');check(q.promptVi&&q.explanationVi&&q.stimulus,`Câu ${q.id}`);q.relatedVocabularyIds.forEach(id=>{const v=m.vocabulary.get(id);check(v,`Tham chiếu ${id}`);if(v&&owner){const intro=m.lessons.get(v.introducedInLessonId);check(a.kind==='lesson'?intro.order<=owner.order:Number(intro.weekId.slice(1))<=owner.order,`Từ chưa học ${q.id}`);}});if(q.type==='reorder'){check(q.tokens.length>1&&new Set(q.tokens.map(t=>t.id)).size===q.tokens.length,`Token ${q.id}`);check(q.acceptedTokenSequences.length>0,`Chuỗi rỗng ${q.id}`);q.acceptedTokenSequences.forEach(seq=>check(seq.length===q.tokens.length&&new Set(seq).size===q.tokens.length&&seq.every(id=>q.tokens.some(t=>t.id===id)),`Chuỗi ${q.id}`));}else{check(['multipleChoice','fillBlank'].includes(q.type),`Loại ${q.id}`);check(q.options.length>=2&&new Set(q.options.map(o=>o.id)).size===q.options.length&&new Set(q.options.map(o=>o.label)).size===q.options.length&&q.options.some(o=>o.id===q.correctOptionId),`Đáp án ${q.id}`);}});});
    return errors;
  };
  const validateState=(s,c)=>{
    const m=maps(c),bad=msg=>{throw new Error(msg);};
    const obj=(v,label)=>{if(!v||typeof v!=='object'||Array.isArray(v))bad(`${label}: cần đối tượng.`);if(Object.keys(v).some(k=>['__proto__','prototype','constructor'].includes(k)))bad(`${label}: khóa không an toàn.`);};
    const keys=(v,allowed,label)=>{obj(v,label);if(Object.keys(v).some(k=>!allowed.includes(k)))bad(`${label}: trường chưa được hỗ trợ.`);if(allowed.some(k=>!Object.hasOwn(v,k)))bad(`${label}: thiếu trường.`);};
    const str=(v,max,label)=>{if(typeof v!=='string'||v.length>max)bad(`${label}: văn bản không hợp lệ.`);};
    const bool=(v,label)=>{if(typeof v!=='boolean')bad(`${label}: cần đúng/sai.`);};
    const int=(v,min,max,label)=>{if(!Number.isSafeInteger(v)||v<min||v>max)bad(`${label}: số ngoài phạm vi.`);};
    const ts=(v,label,nullable=false)=>{if(nullable&&v===null)return;if(typeof v!=='string'||!/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/.test(v)||!Number.isFinite(Date.parse(v))||new Date(v).toISOString()!==v)bad(`${label}: thời điểm không hợp lệ.`);};
    const date=(v,label)=>{if(typeof v!=='string'||!/^\d{4}-\d\d-\d\d$/.test(v))bad(`${label}: ngày không hợp lệ.`);const [y,mo,d]=v.split('-').map(Number);if(y<2000||y>2200||localDate(new Date(y,mo-1,d))!==v)bad(`${label}: ngày không tồn tại.`);};
    const id=(v,map,label)=>{if(typeof v!=='string'||!map.has(v))bad(`${label}: ID nội dung không tồn tại.`);};
    const list=(v,max,label)=>{if(!Array.isArray(v)||v.length>max)bad(`${label}: danh sách không hợp lệ.`);};
    keys(s,['schemaVersion','contentVersion','revision','settings','navigation','lessonProgress','assessmentProgress','reviewState','difficultVocabularyIds','practiceNotes','activityLog','historyTruncated','updatedAt'],'Bản sao');
    if(s.schemaVersion!==1)bad('Phiên bản dữ liệu chưa được hỗ trợ.');if(s.contentVersion!==c.contentVersion)bad('Phiên bản giáo trình khác; chưa có phép chuyển đổi ID.');
    int(s.revision,0,Number.MAX_SAFE_INTEGER-1,'Lần lưu');ts(s.updatedAt,'Cập nhật');bool(s.historyTruncated,'Lịch sử');
    keys(s.settings,['dailyMinutes','startDate','showPinyin','showMeaning','chineseFontSize','selectedVoiceKey','speechRate'],'Cài đặt');const t=s.settings;
    if(![20,45,60].includes(t.dailyMinutes)||![30,34,40,44].includes(t.chineseFontSize)||![.75,1].includes(t.speechRate))bad('Cài đặt ngoài phạm vi.');date(t.startDate,'Ngày bắt đầu');bool(t.showPinyin,'Pinyin');bool(t.showMeaning,'Nghĩa');str(t.selectedVoiceKey,500,'Giọng đọc');
    keys(s.navigation,['lastLessonId','lastSectionId'],'Vị trí');if(s.navigation.lastLessonId!==null)id(s.navigation.lastLessonId,m.lessons,'Bài gần nhất');
    if(s.navigation.lastSectionId!==null){str(s.navigation.lastSectionId,100,'Phần bài');const l=m.lessons.get(s.navigation.lastLessonId);if(!l||!['overview','knowledge','vocab','grammar','dialogue','practice','quiz'].some(x=>s.navigation.lastSectionId===`${l.id}-${x}`))bad('Phần bài không tồn tại.');}
    obj(s.assessmentProgress,'Kết quả');for(const [aid,p] of Object.entries(s.assessmentProgress)){
      id(aid,m.assessments,'Đề kiểm tra');keys(p,['latestScore','bestScore','attemptCount'],'Điểm');int(p.attemptCount,1,1000000,'Số lượt');const total=m.assessments.get(aid).questions.length;
      for(const x of [p.latestScore,p.bestScore]){keys(x,['correct','total'],'Điểm số');if(x.total!==total)bad('Tổng câu không khớp.');int(x.correct,0,total,'Số đúng');}if(p.bestScore.correct<p.latestScore.correct)bad('Điểm cao nhất nhỏ hơn điểm mới nhất.');
    }
    obj(s.lessonProgress,'Tiến độ');for(const [lid,p] of Object.entries(s.lessonProgress)){
      id(lid,m.lessons,'Bài');keys(p,['startedAt','contentConfirmedAt','completedAt'],'Tiến độ bài');ts(p.startedAt,'Bắt đầu');ts(p.contentConfirmedAt,'Xác nhận',true);ts(p.completedAt,'Hoàn thành',true);
      if(p.contentConfirmedAt&&p.contentConfirmedAt<p.startedAt)bad('Xác nhận trước khi bắt đầu.');
      if(p.completedAt&&(!p.contentConfirmedAt||p.completedAt<p.contentConfirmedAt||!pass(s.assessmentProgress[m.lessons.get(lid).assessmentId]?.bestScore)))bad('Hoàn thành bài không có xác nhận và điểm đạt.');
    }
    list(s.difficultVocabularyIds,c.vocabulary.length,'Từ khó');if(new Set(s.difficultVocabularyIds).size!==s.difficultVocabularyIds.length)bad('Từ khó trùng.');s.difficultVocabularyIds.forEach(v=>id(v,m.vocabulary,'Từ khó'));
    const enrolled=new Set(c.lessons.filter(l=>s.lessonProgress[l.id]?.completedAt).flatMap(l=>l.vocabularyIds));obj(s.reviewState,'Lịch ôn');
    for(const [vid,r] of Object.entries(s.reviewState)){
      id(vid,m.vocabulary,'Từ ôn');keys(r,['vocabularyId','stage','dueAt','lastReviewedAt','reviewCount','lapseCount','isDifficult'],'Trạng thái ôn');if(r.vocabularyId!==vid||!enrolled.has(vid))bad('Từ ôn chưa có bài hoàn thành tương ứng.');
      int(r.stage,0,5,'Mức ôn');ts(r.dueAt,'Hạn ôn');ts(r.lastReviewedAt,'Lần ôn',true);int(r.reviewCount,0,1000000,'Số lần ôn');int(r.lapseCount,0,r.reviewCount,'Số lần quên');bool(r.isDifficult,'Đánh dấu khó');
      if((r.reviewCount===0)!==(r.lastReviewedAt===null)||r.stage>r.reviewCount||r.isDifficult!==s.difficultVocabularyIds.includes(vid))bad('Bộ đếm hoặc cờ từ khó không nhất quán.');
    }
    if([...enrolled].some(v=>!Object.hasOwn(s.reviewState,v)))bad('Bản sao thiếu từ đã đăng ký ôn.');
    obj(s.practiceNotes,'Tự luyện');for(const [lid,p] of Object.entries(s.practiceNotes)){id(lid,m.lessons,'Bài tự luyện');keys(p,['text','rubric','updatedAt'],'Ghi chú');str(p.text,10000,'Ghi chú');list(p.rubric,4,'Rubric');if(p.rubric.length!==4)bad('Rubric cần 4 tiêu chí.');p.rubric.forEach(x=>int(x,0,2,'Tự đánh giá'));ts(p.updatedAt,'Ghi chú');}
    list(s.activityLog,5000,'Nhật ký');const eventIds=new Set();for(const e of s.activityLog){keys(e,['id','occurredAt','localDate','type','entityId'],'Hoạt động');str(e.id,150,'ID sự kiện');if(!e.id||eventIds.has(e.id))bad('ID sự kiện trùng hoặc rỗng.');eventIds.add(e.id);ts(e.occurredAt,'Hoạt động');date(e.localDate,'Ngày học');if(!['assessment','review','freeReview'].includes(e.type))bad('Loại hoạt động không hợp lệ.');id(e.entityId,e.type==='assessment'?m.assessments:m.vocabulary,'Hoạt động');}
    return clone(s);
  };
  const parseBackup=(text,c)=>{
    if(new TextEncoder().encode(text).length>MAX_BYTES)throw new Error('Bản sao vượt 5 MiB.');
    let envelope;try{envelope=JSON.parse(text);}catch{throw new Error('Không đọc được JSON.');}
    if(envelope&&Object.hasOwn(envelope,'state')){
      if(Object.keys(envelope).sort().join(',')!=='exportedAt,format,state'||envelope.format!=='zhBeginner.backup.v1'||typeof envelope.exportedAt!=='string'||!Number.isFinite(Date.parse(envelope.exportedAt)))throw new Error('Định dạng bản sao không hợp lệ.');
      return validateState(envelope.state,c);
    }return validateState(envelope,c);
  };
  const backup=s=>JSON.stringify({format:'zhBeginner.backup.v1',exportedAt:stamp(),state:s},null,2);
  return {KEY,MAX_BYTES,localDate,nextDay,stamp,uid,clone,vi,py,pass,grade,review,newReview,due,streak,defaults,addActivity,complete,recordAssessment,maps,validateCourse,validateState,parseBackup,backup};
})();

/* Storage owns revisions and never replaces damaged bytes implicitly. */
function createStore(course,storage,onChange=()=>{}){
  let state=Core.defaults(course),writable=true,damaged=null,conflict=false,baseRaw=null,warning='';
  const read=()=>storage.getItem(Core.KEY);
  function init(){
    try{
      baseRaw=read();if(baseRaw!==null){try{state=Core.parseBackup(baseRaw,course);}catch(e){damaged=baseRaw;warning='Dữ liệu đã lưu bị lỗi. Bản gốc được giữ để tải xuống; tiến độ hiện tại chỉ giữ trong phiên này.';}}
      storage.setItem(Core.KEY+'.probe','1');storage.removeItem(Core.KEY+'.probe');
    }catch(e){writable=false;warning='Tiến độ chỉ được giữ trong phiên này. Trình duyệt không cho lưu hoặc đã hết dung lượng; hãy xuất bản sao JSON.';}
  }
  init();
  function commit(change,{replace=false}={}){
    if(conflict){onChange();return false;}
    if(writable){
      try{const raw=read();if(raw!==baseRaw){conflict=true;warning='Dữ liệu đã thay đổi ở tab khác. Hãy đồng bộ trước khi lưu tiếp.';onChange();return false;}}
      catch{writable=false;warning='Tiến độ chỉ được giữ trong phiên này. Không đọc được bộ nhớ; hãy xuất JSON.';}
    }
    let draft=Core.clone(state);try{const result=change(draft);if(result)draft=result;draft.revision=Math.max(state.revision,draft.revision)+1;draft.updatedAt=Core.stamp();Core.validateState(draft,course);}catch(e){warning='Không thể áp dụng thay đổi: '+e.message;onChange();return false;}
    if(replace&&damaged){damaged=null;}
    if(writable&&!damaged){try{const raw=JSON.stringify(draft);storage.setItem(Core.KEY,raw);baseRaw=raw;warning='';}catch{writable=false;warning='Tiến độ chỉ được giữ trong phiên này. Lưu không thành công; hãy xuất JSON trước khi đóng.';}}
    state=draft;onChange();return true;
  }
  function external(raw){if(raw===baseRaw)return;conflict=true;warning='Dữ liệu đã thay đổi ở tab khác. Lượt đang làm cần bắt đầu lại sau khi đồng bộ.';onChange();}
  function sync(){try{const raw=read();const fresh=raw===null?Core.defaults(course):Core.parseBackup(raw,course);state=fresh;baseRaw=raw;conflict=false;damaged=null;warning='';onChange();return true;}catch(e){warning='Chưa đồng bộ được: '+e.message+' Bạn vẫn có thể xuất tiến độ trong phiên.';onChange();return false;}}
  return {get state(){return state;},get warning(){return warning;},get writable(){return writable&&!damaged;},get conflict(){return conflict;},get damaged(){return damaged;},commit,external,sync};
}
