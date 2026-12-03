import React,{useEffect,useState} from 'react';
import {t,getLanguage} from './i18n';

type Config={apiKey:string;authDomain:string;projectId:string;appId:string};
type Props={onLogin:(token:string)=>Promise<void>};
const base='https://www.gstatic.com/firebasejs/13.4.0/';
let sdkPromise:Promise<any>|undefined;
function load(config:Config){
  if(!sdkPromise) sdkPromise=Promise.all([import(/* @vite-ignore */ base+'firebase-app.js'),import(/* @vite-ignore */ base+'firebase-auth.js')]).then(async ([app,auth])=>{
    const a=auth.getAuth(app.initializeApp(config,'sql-mentor-auth'));
    await auth.setPersistence(a,auth.inMemoryPersistence);
    return {a,auth};
  }).catch(e=>{sdkPromise=undefined;throw e});
  return sdkPromise;
}
export async function signOutFirebase(){if(sdkPromise){const {a,auth}=await sdkPromise;await auth.signOut(a)}}
export default function FirebaseLogin({onLogin}:Props){
 const [config,C]=useState<Config|null>(null),[email,E]=useState(''),[password,P]=useState(''),[consent,S]=useState(false),[busy,B]=useState(false),[msg,M]=useState('');
 useEffect(()=>{fetch('/api/firebase/config',{cache:'no-store'}).then(r=>r.ok?r.json():null).then(j=>C(j?.config??null)).catch(()=>C(null))},[]);
 if(!config)return null;
 async function run(mode:'login'|'register'|'google'|'reset'|'verify'){
  if(!consent||busy||!config)return;
  if(mode!=='google'&&!email.trim()){M('Введите электронную почту');return}
  if(mode==='register'&&password.length<12){M('Пароль должен содержать не менее 12 символов');return}
  B(true);M('');
  try{
   const {a,auth}=await load(config);a.languageCode=getLanguage()==='kk'?'en':getLanguage();
   if(mode==='reset'){
    try{await auth.sendPasswordResetEmail(a,email.trim())}catch{/* Avoid account enumeration. */}
    M('Если аккаунт существует, письмо для восстановления будет отправлено.');return;
   }
   let user:any;
   if(mode==='google')user=(await auth.signInWithPopup(a,new auth.GoogleAuthProvider())).user;
   else if(mode==='register')user=(await auth.createUserWithEmailAndPassword(a,email.trim(),password)).user;
   else user=(await auth.signInWithEmailAndPassword(a,email.trim(),password)).user;
   await user.reload();
   if(!user.emailVerified){
    if(mode==='register'||mode==='verify'){await auth.sendEmailVerification(user);M('Письмо отправлено. Подтвердите адрес и войдите снова.')}else M('Подтвердите электронную почту перед входом.');
    return;
   }
   const id_token=await user.getIdToken(true);
   const r=await fetch('/api/firebase/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id_token,consent:true})});
   const j=await r.json();if(!r.ok){M(typeof j.detail==='string'?j.detail:'Не удалось завершить вход');return}
   await onLogin(j.token);P('');
  }catch{M('Не удалось завершить вход. Проверьте данные или повторите позже.');}
  finally{B(false);try{await signOutFirebase()}catch{/* App session is separate. */}}
 }
 return <section className="firebase-auth"><h2>{t('Вход с настоящей почтой')}</h2><p>{t('Почта обрабатывается Firebase. В Neon сохраняются учебный псевдоним, роль и результаты. Преподаватель видит учебную активность своей группы.')}</p><label><input type="checkbox" checked={consent} onChange={e=>S(e.target.checked)}/> {t('Я ознакомился с правилами обработки данных')}</label><label>{t('Email')}<input type="email" value={email} autoComplete="email" maxLength={254} onChange={e=>E(e.target.value)}/></label><label>{t('Пароль')}<input type="password" value={password} autoComplete="current-password" maxLength={128} onChange={e=>P(e.target.value)}/></label><button type="button" disabled={!consent||busy} onClick={()=>run('login')}>{t('Войти')}</button><button type="button" disabled={!consent||busy} onClick={()=>run('register')}>{t('Создать аккаунт')}</button><button type="button" className="secondary" disabled={!consent||busy} onClick={()=>run('google')}>{t('Войти через Google')}</button><button type="button" className="secondary" disabled={!consent||busy} onClick={()=>run('verify')}>{t('Повторно отправить подтверждение')}</button><button type="button" className="secondary" disabled={!consent||busy} onClick={()=>run('reset')}>{t('Забыли пароль?')}</button><p role="status">{t(msg)}</p></section>;
}
