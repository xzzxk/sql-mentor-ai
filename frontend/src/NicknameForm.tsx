import React,{useState} from 'react';
import {t as translate,type Lang} from './i18n';
export default function NicknameForm({user,lang,save,refresh}:{user:any;lang:Lang;save:(name:string)=>Promise<any>;refresh:()=>Promise<void>}){
 const [name,Name]=useState<string>(user.name),[busy,Busy]=useState(false),[message,Message]=useState(''),[error,ErrorState]=useState(false);
 const next=Number(user.nickname_next_change||0),locked=next*1000>Date.now();
 async function submit(e:React.FormEvent){e.preventDefault();if(busy||locked)return;Busy(true);Message('');ErrorState(false);try{const u=await save(name);Name(u.name);Message('Никнейм сохранён')}catch(e){ErrorState(true);Message(e instanceof Error?e.message:String(e));try{await refresh()}catch{}}finally{Busy(false)}}
 return <form onSubmit={submit}><h2>{translate('Настройки профиля')}</h2><label>{translate('Никнейм')}<input value={name} onChange={e=>Name(e.target.value)} minLength={3} maxLength={30} required disabled={locked||busy}/></label><p>{translate('Никнейм можно менять один раз в 30 дней')}</p>{locked&&<p>{translate('Следующая смена:')} {new Date(next*1000).toLocaleString(lang==='kk'?'kk-KZ':lang==='en'?'en-GB':'ru-RU')}</p>}<button disabled={busy||locked||name.trim()===user.name||name.trim().length<3}>{translate('Сохранить никнейм')}</button><p role={error?'alert':'status'}>{translate(message)}</p></form>
}
