(()=>{'use strict';
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');document.body.classList.add('js');
/* intro */
const boot=$('.boot');
if(boot){let seen=false;try{seen=!!sessionStorage.getItem('ce-intro')}catch(e){}
 if(RM||seen){boot.remove()}else{try{sessionStorage.setItem('ce-intro','1')}catch(e){}
  boot.hidden=false;let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('open');setTimeout(()=>boot.classList.add('out'),700);setTimeout(()=>boot.remove(),1300);removeEventListener('keydown',end)};
  boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,1500)}}
/* split headings */
$$('[data-split]').forEach(h=>{if(h.querySelector('.w'))return;const walk=(n)=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const f=document.createDocumentFragment();parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}const w=document.createElement('span');w.className='w';const wi=document.createElement('span');wi.className='wi';wi.textContent=p;w.appendChild(wi);f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};walk(h);$$('.wi',h).forEach((w,i)=>w.style.setProperty('--wi',i))});
/* reveal */
const revealEls=$$('[data-r],[data-split],.box,.credits,.take,.boxes');
if(RM||!('IntersectionObserver' in window)){revealEls.forEach(e=>e.classList.add('in'))}else{
 const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});revealEls.forEach(e=>io.observe(e))}
/* nav */
const bg=$('.burger'),mn=$('#mnav');
if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')!=='true';bg.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu')});
$$('.dd-btn').forEach(b=>b.addEventListener('click',()=>{const d=b.closest('.dd');const o=!d.classList.contains('open');d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}));
document.addEventListener('click',e=>{$$('.dd.open').forEach(d=>{if(!d.contains(e.target)){d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded','false')}})});
addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.dd.open').forEach(d=>{d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded','false')});if(mn&&mn.classList.contains('open'))bg.click()}});
/* scroll meter + mobile bar */
const mbar=$('.mbar');let tk=false;
const onS=()=>{const h=document.documentElement;const p=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);h.style.setProperty('--sp',Math.min(1,Math.max(0,p)).toFixed(4));if(mbar)mbar.classList.toggle('show',h.scrollTop>420);tk=false};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();
/* live status (America/New_York) */
const H={0:[9,17],1:[9,17],2:[9,17],3:[9,17],4:[9,17],5:[10,17],6:[9,17]};/* 0=Mon */
const DN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
function nowNY(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const o={};p.forEach(x=>o[x.type]=x.value);const wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(o.weekday);return{d:wd,m:(+o.hour%24)*60+(+o.minute)}}
const fmt=h=>h>12?(h-12)+' PM':h===12?'12 PM':h+' AM';
function setStatus(){const n=nowNY();const [o,c]=H[n.d];let cls,t;
 if(n.m>=o*60&&n.m<c*60){cls='open';t='Office open now · until '+fmt(c)}
 else if(n.m<o*60){cls='closed';t='Office opens today at '+fmt(o)}
 else{const nd=(n.d+1)%7;cls='closed';t='Office closed · opens '+(nd===0?'Monday':'tomorrow')+' at '+fmt(H[nd][0])}
 $$('[data-status]').forEach(s=>{s.classList.remove('open','closed');s.classList.add(cls);$('.txt',s).textContent=t});
 $$('.hchart li').forEach(li=>{const d=+li.dataset.day;li.classList.toggle('today',d===n.d);const b=$('.hbar',li);let nl=$('.now',b);if(d===n.d){const v=(n.m/60-8)/10;if(v>=0&&v<=1){if(!nl){nl=document.createElement('span');nl.className='now';b.appendChild(nl)}nl.style.setProperty('--n',v.toFixed(3))}else if(nl)nl.remove()}else if(nl)nl.remove()})}
setStatus();setInterval(setStatus,60000);
/* marquee prop */
const prop=$('.hero-prop');
if(prop){const sl=$$('.slide',prop),ch=$$('.setchip',prop),cap=$('[data-cap]',prop),fl=$('.flash',prop);let i=0,timer=null,user=false,vis=true;
 const go=(n,manual)=>{n=(n+sl.length)%sl.length;if(n===i)return;if(!RM&&fl){fl.classList.remove('go');void fl.offsetWidth;fl.classList.add('go')}
  sl[i].classList.remove('on');sl[i].setAttribute('aria-hidden','true');i=n;const im=$('img',sl[i]);if(im)im.loading='eager';sl[i].classList.add('on');sl[i].removeAttribute('aria-hidden');
  ch.forEach((c,k)=>c.setAttribute('aria-pressed',k===i));cap.textContent=ch[i].textContent.trim();if(manual)user=true};
 ch.forEach((c,k)=>c.addEventListener('click',()=>go(k,true)));$('.mprev',prop).addEventListener('click',()=>go(i-1,true));$('.mnext',prop).addEventListener('click',()=>go(i+1,true));
 setTimeout(()=>$$('img',prop).forEach(m=>m.loading='eager'),1200);
 const tick=()=>{if(!user&&vis&&!document.hidden&&!prop.matches(':hover')&&!prop.contains(document.activeElement))go(i+1)};
 if(!RM){timer=setInterval(tick,4600);new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(prop)}}
/* odometer handled by .in class on .box */
/* glitter canvas */
$$('canvas.glitter').forEach(cv=>{const ctx=cv.getContext('2d');let W,Hh,P=[],run=false,raf;const dpr=Math.min(2,devicePixelRatio||1);
 const size=()=>{const r=cv.getBoundingClientRect();W=r.width;Hh=r.height;cv.width=W*dpr;cv.height=Hh*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);const n=Math.min(160,Math.round(W*Hh/9000));P=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*Hh,r:Math.random()*1.8+.4,vy:Math.random()*.25+.06,vx:(Math.random()-.5)*.15,t:Math.random()*6.28,s:Math.random()*.04+.01}))};
 const draw=()=>{ctx.clearRect(0,0,W,Hh);for(const p of P){p.t+=p.s;p.y+=p.vy;p.x+=p.vx;if(p.y>Hh+4){p.y=-4;p.x=Math.random()*W}const a=.35+.65*Math.abs(Math.sin(p.t));ctx.globalAlpha=a;ctx.fillStyle=p.r>1.6?'#fff4d0':'#e9c97e';ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,6.283);ctx.fill();if(p.r>1.9&&a>.95){ctx.globalAlpha=a*.5;ctx.fillRect(p.x-p.r*3,p.y-.3,p.r*6,.6);ctx.fillRect(p.x-.3,p.y-p.r*3,.6,p.r*6)}}ctx.globalAlpha=1};
 const loop=()=>{draw();if(run)raf=requestAnimationFrame(loop)};
 size();addEventListener('resize',()=>{size();if(!run)draw()});
 if(RM){draw();return}
 new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!run){run=true;loop()}else if(!v){run=false;cancelAnimationFrame(raf)}}).observe(cv)});
/* tilt */
if(!RM&&matchMedia('(hover:hover)').matches){$$('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*7}deg) rotateX(${-y*7}deg) translateY(-4px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
 $$('[data-mag]').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.12}px,${(e.clientY-r.top-r.height/2)*.2}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}
/* lightbox */
const lb=$('.tlb');
if(lb){const im=$('img',lb),cp=$('.tlb-c',lb);let list=[],k=0,last=null;
 const show=()=>{const b=list[k];im.src=b.dataset.full;im.alt=$('img',b).alt;cp.textContent=$('img',b).alt+' ('+(k+1)+' of '+list.length+')'};
 const open=b=>{const cont=b.closest('.wall,.strip')||document;list=$$('.lbx',cont).filter(x=>!x.closest('[hidden]')&&x.offsetParent!==null);k=list.indexOf(b);last=b;show();lb.hidden=false;document.body.style.overflow='hidden';$('.tlb-x',lb).focus()};
 const close=()=>{lb.hidden=true;im.removeAttribute('src');document.body.style.overflow='';if(last)last.focus()};
 $$('.lbx').forEach(b=>b.addEventListener('click',()=>open(b)));
 $('.tlb-x',lb).addEventListener('click',close);$('.tlb-p',lb).addEventListener('click',()=>{k=(k-1+list.length)%list.length;show()});$('.tlb-n',lb).addEventListener('click',()=>{k=(k+1)%list.length;show()});
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 lb.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='ArrowRight')$('.tlb-n',lb).click();if(e.key==='ArrowLeft')$('.tlb-p',lb).click();if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)(d<0?$('.tlb-n',lb):$('.tlb-p',lb)).click();sx=null})}
/* gallery filters */
$$('.fchip').forEach(c=>c.addEventListener('click',()=>{const f=c.dataset.f;$$('.fchip').forEach(x=>x.setAttribute('aria-pressed',x===c));$$('.wall-i').forEach(i=>{i.hidden=!(f==='all'||i.dataset.k===f);if(!i.hidden){const m=$('img',i);if(m)m.loading='eager'}})}));
/* planner */
const pf=$('[data-planner]');
if(pf){const q=new URLSearchParams(location.search).get('event');const map={weddings:'wedding',quinceaneras:'quinceanera',celebrations:'birthday',corporate:'corporate'};
 if(q){const r=$(`input[data-k="${map[q]||q}"]`,pf);if(r)r.checked=true}
 const out=$('[data-out]',pf),g=pf.elements.guests,go=pf.elements.gout;
 const build=()=>{let ev=(pf.querySelector('input[name=event]:checked')||{}).value||'event';if(ev==='Something else')ev='event';const d=pf.elements.date.value;const nm=pf.elements.name.value.trim();const col=pf.elements.colors.value.trim();const m=pf.elements.msg.value.trim();
  let dt='';if(d){const x=new Date(d+'T12:00:00');dt=x.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',year:'numeric'})}
  go.value=g.value;
  const t=`Hi Celebrity Events! ${nm?'This is '+nm+'. ':''}I'm planning a ${ev.toLowerCase()}${dt?' on '+dt:''} for about ${g.value} guests.${col?' Colors/theme: '+col+'.':''}${m?' '+m:''} Could you send me the pricing guide and availability? Thank you!`;
  out.textContent=t;$('[data-send=sms]',pf).href='sms:+19046101069?&body='+encodeURIComponent(t);$('[data-send=mail]',pf).href='mailto:events@celebritybanquethalls.com?subject='+encodeURIComponent(ev+' inquiry'+(dt?' · '+dt:''))+'&body='+encodeURIComponent(t);pf._last=t;return t};
 pf.addEventListener('input',build);pf.addEventListener('change',build);pf.addEventListener('submit',e=>e.preventDefault());pf._build=build;build()}
/* demo tab */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('ce-demo'))dm.remove()}catch(e){}const x=$('.demo button');x&&x.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('ce-demo',1)}catch(e){}})}
/* easter egg: type "action" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;if(!e.key||e.key.length!==1)return;buf=(buf+e.key.toLowerCase()).slice(-6);if(buf==='action'){buf='';const b=document.createElement('div');b.className='egg-badge';b.textContent='🎬 And… action!';document.body.appendChild(b);if(!RM){const f=document.createElement('div');f.className='egg-burst';document.body.appendChild(f);setTimeout(()=>f.remove(),700)}setTimeout(()=>b.remove(),2500)}});
})();
