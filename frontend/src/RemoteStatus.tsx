import React,{useEffect,useState} from 'react';
import type {Lang} from './i18n';
export default function RemoteStatus({api,token,lang}:{api:any,token:string,lang:Lang}){
 const [state,S]=useState<any>(null);
 useEffect(()=>{let active=true;let timer:ReturnType<typeof setTimeout>;S(null);
 async function poll(){try{const v=await api('remote-ai/status',undefined,token);if(active){S(v);if(v.enabled)timer=setTimeout(poll,5000)}}catch{if(active){S(null);timer=setTimeout(poll,10000)}}}
 poll();return()=>{active=false;clearTimeout(timer)}},[api,token]);
 if(!state?.enabled)return null;
 const text=state.busy?['Qwen: занята','Qwen: бос емес','Qwen: busy']:state.online?['Qwen: онлайн','Qwen: онлайн','Qwen: online']:['Qwen: офлайн','Qwen: офлайн','Qwen: offline'];
 return <small role="status" title={lang==='en'?'Fictional-data remote demo only':lang==='kk'?'Тек ойдан шығарылған деректер':'Только демо с вымышленными данными'}>{text[lang==='kk'?1:lang==='en'?2:0]}</small>
}
