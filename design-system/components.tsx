// PROPOSED source examples. Requires an existing React host; no packages installed.
import type { ButtonHTMLAttributes, InputHTMLAttributes, ReactNode } from 'react';
import './tokens.css';
export function Button({busy=false,children,disabled,...props}:ButtonHTMLAttributes<HTMLButtonElement>&{busy?:boolean}) {
  return <button type="button" {...props} className="ds-button" disabled={disabled||busy} aria-busy={busy||undefined}>{children}{busy?' — Working…':''}</button>;
}
export function Field({id,label,hint,error,...props}:InputHTMLAttributes<HTMLInputElement>&{id:string;label:string;hint?:string;error?:string}) {
  const described=[hint?`${id}-hint`:null,error?`${id}-error`:null].filter(Boolean).join(' ')||undefined;
  return <div className="ds-field"><label htmlFor={id}>{label}</label><input {...props} id={id} aria-invalid={error?true:undefined} aria-describedby={described}/>{hint&&<p id={`${id}-hint`}>{hint}</p>}{error&&<p id={`${id}-error`}>Error: {error}</p>}</div>;
}
export function Panel({title,children}:{title:string;children:ReactNode}) { return <section className="ds-panel"><h2>{title}</h2>{children}</section>; }
