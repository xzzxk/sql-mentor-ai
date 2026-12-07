import React,{useEffect,useState} from 'react';
import {getLanguage} from './i18n';
export default function BridgePilot({api,token}:{api:(path:string,body?:object,token?:string)=>Promise<any>,token:string}){
 const [data,D]=useState<any>(null),[error,E]=useState(''),[busy,B]=useState(false);
 const lang=getLanguage(),tr=(ru:string,kk:string,en:string)=>lang==='kk'?kk:lang==='en'?en:ru;
 useEffect(()=>{let active=true;let timer:ReturnType<typeof setTimeout>;async function update(){try{const r=await api('teacher/bridge/status',undefined,token);if(active){D(r);if(r.enabled)timer=setTimeout(update,5000)}}catch{if(active)D(null)}}update();return()=>{active=false;clearTimeout(timer)}},[api,token]);
 async function test(){B(true);E('');try{await api('teacher/bridge/test',{},token);D(await api('teacher/bridge/status',undefined,token))}catch(e){E(e instanceof Error?e.message:'Error')}finally{B(false)}}
 if(!data?.enabled)return null;
 const state=data.state;
 return <article className="bridge-pilot"><h2>{tr('Тест связи с Qwen','Qwen байланысын тексеру','Qwen connection test')}</h2><p>{tr('Только фиксированный вымышленный пример SQL. Данные студентов не передаются.','Тек ойдан шығарылған SQL мысалы. Студент деректері жіберілмейді.','Fixed fictional SQL example only. No student data is sent.')}</p><p role="status">{state==='running'||state==='queued'?tr('Выполняется тест','Тексеру орындалуда','Test in progress'):data.online?tr('Компьютер подключён','Компьютер қосылған','Worker connected'):tr('Компьютер недоступен','Компьютер қолжетімсіз','Worker offline')}</p><button disabled={busy||!data.online||state==='running'||state==='queued'} onClick={test}>{tr('Проверить соединение','Байланысты тексеру','Test connection')}</button>{state==='done'&&<p>{data.answer}</p>}{state==='failed'&&<p role="alert">{tr('Модель не ответила','Модель жауап бермеді','Model failed to respond')}</p>}{error&&<p role="alert">{error}</p>}</article>
}
