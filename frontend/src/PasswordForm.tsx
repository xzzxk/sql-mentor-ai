import {t as translate,diagnostic,getLanguage,setLanguage,type Lang} from './i18n';
import React,{useState} from 'react';
export default function PasswordForm({title,submit,cancel}:{title:string,submit:(body:{current_password:string,new_password:string})=>Promise<boolean>,cancel:()=>void}){
 const [current,C]=useState(''),[next,N]=useState(''),[repeat,R]=useState(''),[busy,B]=useState(false),[err,E]=useState('');
 return <form onSubmit={async e=>{e.preventDefault();E('');if(next!==repeat){E("Новые пароли не совпадают");return}B(true);try{if(await submit({current_password:current,new_password:next})){C('');N('');R('')}}catch(e){E(e instanceof Error?e.message:translate("Ошибка"))}finally{B(false)}}}>
 <h2>{translate(title)}</h2><p>{translate("После сброса все активные сеансы этого аккаунта будут завершены.")}</p>
 <label>{translate("Ваш текущий пароль")}<input type="password" autoComplete="current-password" required maxLength={128} value={current} onChange={e=>C(e.target.value)}/></label>
 <label>{translate("Новый пароль")}<input type="password" autoComplete="new-password" required minLength={8} maxLength={128} value={next} onChange={e=>N(e.target.value)}/></label>
 <label>{translate("Повторите новый пароль")}<input type="password" autoComplete="new-password" required minLength={8} maxLength={128} value={repeat} onChange={e=>R(e.target.value)}/></label>
 {err&&<p role="alert">{translate(err)}</p>}<button disabled={busy}>{translate("Сохранить пароль")}</button><button type="button" className="secondary" disabled={busy} onClick={cancel}>{translate("Отмена")}</button></form>
}
