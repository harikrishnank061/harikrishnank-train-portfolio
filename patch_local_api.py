from pathlib import Path

p=Path('public/assets/index-BoLg80tO.js')
s=p.read_text(encoding='utf-8')
a=s.index('async function Ot(')
b=s.index('var jt=s()',a)
replacement='''async function Ot(){try{return JSON.parse(localStorage.getItem("hk-lanterns")||"[]")}catch{return []}}var kt=class extends Error{problem;constructor(e){super(`Lantern refused: ${e}`),this.problem=e}};async function At(e){let id=crypto.randomUUID(),items=await Ot();items.unshift({...e,id,at:new Date().toISOString()});localStorage.setItem("hk-lanterns",JSON.stringify(items.slice(0,24)));return id}'''
p.write_text(s[:a]+replacement+s[b:],encoding='utf-8')
s=p.read_text(encoding='utf-8')
a=s.index('function fn(e=');b=s.index('var pn=',a)
s=s[:a]+'function fn(){return "local"}'+s[b:]
a=s.index('async function _n(e,t,n,r=fetch)');b=s.index('var M=',a)
s=s[:a]+'''async function _n(e){if(e.honeypot.trim())return "dropped";let notes=JSON.parse(localStorage.getItem("hk-postcards")||"[]");notes.unshift({name:e.name.trim(),email:e.email.trim(),message:e.message.trim(),at:new Date().toISOString()});localStorage.setItem("hk-postcards",JSON.stringify(notes.slice(0,24)));return "sent"}'''+s[b:]
p.write_text(s,encoding='utf-8')
