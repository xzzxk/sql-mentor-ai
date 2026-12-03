import React,{useEffect,useState} from 'react';
import Editor from '@monaco-editor/react';
import {loader} from '@monaco-editor/react';
import * as monaco from 'monaco-editor';
import EditorWorker from 'monaco-editor/esm/vs/editor/editor.worker?worker';
(self as any).MonacoEnvironment={getWorker:()=>new EditorWorker()};
loader.config({monaco});
export default function Practice({api,token,initialTopic=0}:{api:any,token:string,initialTopic?:number}){
 const [filter,F]=useState(initialTopic),[level,L]=useState(0),[hint,Hint]=useState(false); const [tasks,T]=useState<any[]>([]),[solved,S]=useState<number[]>([]),[id,I]=useState(1),[sql,Q]=useState('SELECT '),[result,R]=useState<any>(null),[error,E]=useState(''),[busy,B]=useState(false),[history,H]=useState<any[]>([]);
 async function refresh(){const x=await api('practice',undefined,token);T(x.tasks);S(x.solved);H(await api('practice/history',undefined,token));}
 useEffect(()=>{refresh().catch(e=>E(e.message));},[token]);
 const visible=tasks.filter(t=>(!filter||t.topic===filter)&&(!level||t.level===level));
 useEffect(()=>{if(visible.length&&!visible.some(t=>t.id===id)){I(visible[0].id);Q(visible[0].id>=19?'':'SELECT ');R(null);E('');Hint(false);}},[tasks,filter,level,id]);
 async function run(submit:boolean){B(true);E('');try{R(await api('practice/run',{task_id:id,sql,submit},token));await refresh();}catch(e:any){E(e.message);}finally{B(false);}}
 const [pasteStatus,SetPasteStatus]=useState('');
 const current=React.useRef({id,api,token,busy,ready:false});current.current={id,api,token,busy,ready:visible.some(t=>t.id===id)};
 const lastPaste=React.useRef({time:0,source:'',task:0});
 const pasteRequest=React.useRef(0);
 function reportPaste(source:string){
   const x=current.current;if(x.busy||!x.ready)return;
   const now=performance.now(),last=lastPaste.current;
   if(last.task===x.id&&last.source!==source&&now-last.time<300)return;
   lastPaste.current={time:now,source,task:x.id};
   const request=++pasteRequest.current;
   SetPasteStatus(`Задание ${x.id}: сохранение события вставки…`);
   Promise.resolve().then(()=>x.api('practice/event',{task_id:x.id,event_type:'paste'},x.token)).then(()=>{
     if(request===pasteRequest.current)SetPasteStatus(`Задание ${x.id}: событие вставки сохранено.`);
   }).catch((e:any)=>{
     if(request===pasteRequest.current)SetPasteStatus(`Задание ${x.id}: не удалось сохранить событие вставки — ${e?.message||'ошибка запроса'}`);
   });
 }
 const pasteSubscription=React.useRef<any>(null);
 useEffect(()=>()=>pasteSubscription.current?.dispose(),[]);
 const task=visible.find(t=>t.id===id);
 return <section><p className="eyebrow">ПРАКТИКА / SQL</p><h1>SQL-тренажёр</h1><p>Решено {solved.length} из {tasks.length}. SELECT: SQLite (1–18). {tasks.length>18?"Задания 19–31: отдельная учебная среда; в веб-демо 26–28 — проверка синтаксиса MySQL без выполнения.":"В веб-демо доступны 18 заданий SELECT; остальные — в локальной версии."}</p><div className="practice-layout"><article><h3>Задания</h3><label>Тема<select disabled={busy} value={filter} onChange={e=>F(Number(e.target.value))}><option value={0}>Все темы</option>{[[1,"Основы"],[2,"DDL"],[3,"DML"],[4,"SELECT"],[5,"Агрегаты"],[6,"JOIN"],[7,"Подзапросы"],[8,"VIEW"],[9,"Процедуры и функции"],[10,"Триггеры"],[11,"Транзакции"],[12,"Индексы"]].map(([n,t])=><option key={n} value={n}>{t}</option>)}</select></label><label>Уровень<select disabled={busy} value={level} onChange={e=>L(Number(e.target.value))}><option value={0}>Все уровни</option>{[1,2,3,4].map(n=><option key={n} value={n}>{n}</option>)}</select></label>{!visible.length&&<p>Нет заданий по фильтру.</p>}{visible.map(t=><button className={id===t.id?'':'secondary'} key={t.id} disabled={busy} onClick={()=>{I(t.id);Q(t.id>=19?'':'SELECT ');R(null);E('');Hint(false)}}>{solved.includes(t.id)?'✓ ':''}{t.id}. {t.title}</button>)}</article><article><h2>{task?.title}</h2><p>{task?.description}</p>{task?.mode==='syntax'&&<p>Режим: проверка синтаксиса MySQL по учебному шаблону, без выполнения.</p>}{task?.mode==='sqlite'&&id>=19&&<p>Режим: изолированная SQLite, состояние сбрасывается перед запуском.</p>}{task&&<><small>Уровень {task.level} из 4</small><button className="secondary" onClick={()=>Hint(!hint)}>{hint?"Скрыть подсказку":"Подсказка"}</button>{hint&&<p>{task.hint}</p>}</>}<details><summary>Структура учебных таблиц</summary>{id>=19?<><p>lab_students(id INT, name VARCHAR(100), score INT)</p><p>Исходные строки: (1,Ayan,85), (2,Dana,70), (3,Aliya,60). scratch(id INT).</p></>:<><p>students(id, name, score, group_id)</p><p>groups(id, title)</p></>}</details><p><small>В учебном редакторе фиксируется факт вставки SQL (без содержимого буфера). Преподаватель своей группы видит эти события и обращения к помощнику. Это не доказательство списывания.</small></p><div className="editor" onPasteCapture={()=>reportPaste("dom")}><Editor onMount={editor=>{pasteSubscription.current?.dispose();pasteSubscription.current=editor.onDidPaste(()=>reportPaste("monaco"));}} height="230px" language="sql" theme="vs-dark" value={sql} onChange={v=>Q(v||'')} options={{minimap:{enabled:false},fontSize:15,readOnly:busy,automaticLayout:true}}/></div>{pasteStatus&&<p role="status" aria-live="polite"><small>{pasteStatus}</small></p>}<div className="actions"><button className="secondary" disabled={busy} onClick={()=>{Q(id>=19?'':'SELECT ');R(null);E('');Hint(false)}}>Сбросить редактор</button><button disabled={busy||!task||!sql.trim()} onClick={()=>run(false)}>Выполнить</button><button className="secondary" disabled={busy||!task||!sql.trim()} onClick={()=>run(true)}>Проверить решение</button></div>{error&&<p role="alert">{error}</p>}{result&&<div><h3 className={result.verdict==='correct'?'lab-success':''}>{result.message}</h3>{result.columns.length>0&&<div className="result-table"><table><thead><tr>{result.columns.map((c:string,i:number)=><th key={i}>{c}</th>)}</tr></thead><tbody>{result.rows.map((r:any[],i:number)=><tr key={i}>{r.map((v,j)=><td key={j}>{v===null?'NULL':String(v)}</td>)}</tr>)}</tbody></table><p>Строк: {result.rows.length}</p></div>}</div>}</article></div><article className="history"><h3>Цифровой след: последние 30 попыток</h3>{history.length===0?<p>Попыток пока нет.</p>:history.map(h=><div key={h.id} className="attempt"><small>{h.created_at} · Задание {h.task_id} · {({correct:'Верно',incorrect:'Неверно',executed:'Выполнено',error:'Ошибка'} as any)[h.verdict]}</small><pre>{h.query_text}</pre></div>)}</article></section>;
}
