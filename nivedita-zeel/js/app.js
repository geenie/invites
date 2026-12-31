const fmt12 = t => { let [h,m]=t.split(":").map(Number); const ap=h>=12?"PM":"AM"; h=h%12||12; return h+":"+String(m).padStart(2,"0")+" "+ap; };
const start = e => new Date(`${DAY[e.d]}T${e.t}:00${CONFIG.tz}`);
const end   = e => new Date(start(e).getTime()+e.m*60000);
EVENTS.forEach(e=>{e.s=start(e);e.e=end(e)});
const $ = s => document.querySelector(s);
const VERSION = document.body.dataset.version || "bride";
const BASE = document.body.dataset.base || "";
const SCRIPT = {bride:"ta",groom:"gu"}[VERSION] || null;   // script shown next to English traditions
const toast = m => { const t=$("#toast"); t.textContent=m; t.classList.add("show"); clearTimeout(toast.h); toast.h=setTimeout(()=>t.classList.remove("show"),3200); };
const esc = s => s.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));

/* ---------- RENDER EVENTS ---------- */
EVENTS.forEach((e,i)=>{
  const li=document.createElement("li");
  li.className="ev rv"; li.dataset.i=i;
  li.innerHTML=`<div class="ic"><img class="mm" src="${BASE}img/${e.ic}.webp" alt="" loading="lazy"></div>
   <div><h3>${esc(e.n)}<span class="badge n">HAPPENING NOW</span><span class="badge x">UP NEXT</span></h3>
   <span class="time">${fmt12(e.t)}${e.after?" onwards":""}</span>
   ${e.tp?`<div class="tp">${VERSION==="bride"?esc(e.tp):"(Tamil Parallel: "+esc(e.tp)+")"}</div>`:""}
   ${SCRIPT&&e[SCRIPT]?`<div class="tp-script ${SCRIPT}" lang="${SCRIPT}">${esc(e[SCRIPT])}${SCRIPT==="ta"?`<button class="say" type="button" data-i="${i}" aria-label="Listen to ${esc(e.n)} in Tamil" hidden>🔊</button>`:""}</div>`:""}
   <p>${esc(e.x)}</p></div>`;
  $("#tl"+e.d).appendChild(li);
});

const z = n => String(n).padStart(2,"0");

/* ---------- LISTEN (bride version): speaks the Tamil name ---------- */
// Plays audio/tamil/<event-name>.mp3 when that file exists (see audio/tamil/README.md), otherwise the device's own Tamil voice.
// The button stays hidden when neither is available (many desktops have no Tamil voice).
const canSpeak = "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;
const tamilVoice = () => canSpeak && speechSynthesis.getVoices().find(v=>/^ta([-_]|$)/i.test(v.lang));
function refreshSay(){
  document.querySelectorAll(".say").forEach(b=>{ b.hidden=!(EVENTS[+b.dataset.i].audioOk||tamilVoice()) });
}
if(SCRIPT==="ta")EVENTS.forEach(e=>{                       // look for a recording of each Tamil name
  if(!e.ta)return;
  e.audio=e.audio||"audio/tamil/"+e.n.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")+".mp3";
  fetch(BASE+e.audio,{method:"HEAD"}).then(r=>{e.audioOk=r.ok&&/audio|octet/.test(r.headers.get("content-type")||"");refreshSay()}).catch(()=>{});
});
if(canSpeak)speechSynthesis.addEventListener("voiceschanged",refreshSay);
refreshSay();
let sayAudio=null;
document.addEventListener("click",ev=>{
  const b=ev.target.closest(".say"); if(!b)return;
  const e=EVENTS[+b.dataset.i];
  if(canSpeak)speechSynthesis.cancel();
  if(sayAudio){sayAudio.pause();sayAudio=null}
  document.querySelectorAll(".say.on").forEach(x=>x.classList.remove("on"));
  b.classList.add("on");
  MUSIC&&MUSIC.duck(true);
  const done=()=>{b.classList.remove("on");MUSIC&&MUSIC.duck(false)};
  if(e.audioOk){
    sayAudio=new Audio(BASE+e.audio); sayAudio.onended=done; sayAudio.onerror=()=>{done();toast("Couldn't play the audio")};
    sayAudio.play().catch(()=>{done();toast("Couldn't play the audio")});
  }else{
    try{
      const u=new SpeechSynthesisUtterance(e.ta.replace(/\s*\/\s*/g,", ").replace(/&/g,"மற்றும்"));
      u.lang="ta-IN"; u.voice=tamilVoice(); u.rate=.85; u.onend=u.onerror=done;
      speechSynthesis.speak(u);
    }catch(err){done()}
  }
});

/* ---------- TABS ---------- */
function showDay(d,focus,jump){
  [1,2].forEach(n=>{
    $("#t"+n).setAttribute("aria-selected",n===d);
    $("#p"+n).hidden=n!==d;
  });
  document.querySelectorAll(`#p${d} .rv`).forEach(el=>el.classList.add("in"));
  if(focus)$("#t"+d).focus();
  // bride version: after switching day, bring that day's first event to the top (just under the sticky day tabs)
  if(jump&&VERSION==="bride"){
    const tabs=$(".tabs"), y=$("#p"+d).getBoundingClientRect().top+scrollY-((parseFloat(getComputedStyle(tabs).top)||0)+tabs.offsetHeight+10);
    scrollTo({top:Math.max(0,y)});
  }
}
[1,2].forEach(n=>$("#t"+n).addEventListener("click",()=>showDay(n,false,true)));
document.querySelector(".tabs").addEventListener("keydown",e=>{
  if(e.key==="ArrowRight")showDay(2,true,true); if(e.key==="ArrowLeft")showDay(1,true,true);
});

/* ---------- LIVE STATE: countdown, now/next, auto day ---------- */
const FIRST=EVENTS[0].s, LAST=EVENTS[EVENTS.length-1].e;
function tick(){
  const now=new Date();
  // countdown
  if(now<FIRST){
    let s=Math.floor((FIRST-now)/1000);
    const d=Math.floor(s/86400); s%=86400; const h=Math.floor(s/3600); s%=3600; const m=Math.floor(s/60);
    $("#cdD").textContent=d; $("#cdH").textContent=z(h); $("#cdM").textContent=z(m); $("#cdS").textContent=z(s%60);
  }else if(now<=LAST){
    $("#cdTitle").textContent="THE CELEBRATIONS ARE UNDERWAY";
    $("#cd").outerHTML='<div class="msg" id="cd">Join us — we are celebrating!</div>';
    $("#cdNote").textContent="Kings Resort, Virpur";
  }else if($("#cd").tagName!=="DIV"||!$("#cd").classList.contains("msg")){
    $("#cdTitle").textContent="WITH GRATITUDE";
    $("#cd").outerHTML='<div class="msg" id="cd">Thank you for your blessings</div>';
    $("#cdNote").textContent="Nivedita & Zeel";
  }
  // now / next
  let nextSet=false;
  document.querySelectorAll(".ev").forEach(li=>{
    const e=EVENTS[+li.dataset.i];
    li.classList.toggle("now",now>=e.s&&now<e.e);
    li.classList.toggle("past",now>=e.e);
    const nx=!nextSet&&now<e.s&&now>=new Date(FIRST-1);
    li.classList.toggle("next",nx&&now>=FIRST); if(now<e.s)nextSet=true;
  });
}
tick(); setInterval(tick,1000);
// open the relevant day automatically
(function(){const n=new Date(); showDay(n>=new Date(`${DAY[2]}T00:00:00${CONFIG.tz}`)&&n<=LAST?2:1)})();

/* ---------- BACKGROUND MUSIC (YouTube player, audio only) ---------- */
// Starts when the guest taps the gate (browsers only allow sound after a tap). A round button lets them mute it.
// Guests who skip the gate, or muted it before, get the button in "off" state and no sound until they tap it.
const MUSIC = (function(){
  const cfg=CONFIG.music; if(!cfg||!cfg.ytId)return null;
  const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  const btn=document.createElement("button"); btn.id="music"; btn.type="button"; btn.hidden=true; document.body.appendChild(btn);
  const host=document.createElement("div"); host.id="ytp"; host.setAttribute("aria-hidden","true"); host.innerHTML='<div id="ytp-i"></div>'; document.body.appendChild(host);
  let player=null, ready=false, want=false, ducked=false, resume=false;
  const level=()=>ducked?12:(cfg.volume||40);
  function paint(){ btn.textContent=want?"🔊":"🔇"; btn.classList.toggle("on",want); btn.setAttribute("aria-pressed",String(want));
    btn.setAttribute("aria-label",want?"Turn the music off":"Turn the music on"); btn.title=btn.getAttribute("aria-label"); }
  function play(){
    want=true; paint(); if(!ready)return;
    player.setVolume(level()); player.playVideo();
    setTimeout(()=>{ if(want&&ready){const s=player.getPlayerState(); if(s!==1&&s!==3){want=false;paint()}} },3000);   // browser refused to start: show "off" so a tap can start it
  }
  function pause(){ want=false; paint(); if(ready)player.pauseVideo(); }
  window.onYouTubeIframeAPIReady=function(){
    player=new YT.Player("ytp-i",{height:"200",width:"200",videoId:cfg.ytId,host:"https://www.youtube-nocookie.com",
      playerVars:{controls:0,disablekb:1,fs:0,iv_load_policy:3,rel:0,playsinline:1,origin:location.origin},
      events:{
        onReady(){ready=true; if(want)play()},
        onStateChange(e){ if(e.data===0){player.seekTo(0);player.playVideo()} },          // loop
        onError(){btn.hidden=true; want=false}                                            // e.g. embedding switched off for this video
      }});
  };
  const load=()=>{const s=document.createElement("script");s.src="https://www.youtube.com/iframe_api";s.async=true;document.head.appendChild(s)};
  if(location.protocol!=="file:")(document.readyState==="complete"?load():addEventListener("load",load));   // YouTube cannot talk to a page opened straight from disk
  btn.addEventListener("click",()=>{ if(location.protocol==="file:"){toast("Music needs the page opened from a web address, e.g. http://localhost:8000");return} if(want){ls.set("nz-music","off");pause()} else {ls.set("nz-music","on");play()} });
  document.addEventListener("visibilitychange",()=>{
    if(!ready)return;
    if(document.hidden&&want){resume=true;player.pauseVideo()} else if(!document.hidden&&resume){resume=false;player.playVideo()}
  });
  paint();
  return {
    reveal(){btn.hidden=false},                                        // gate skipped: show the button, stay silent
    start(){btn.hidden=false; if(ls.get("nz-music")!=="off")play()},   // gate tapped
    duck(on){ducked=on; if(ready&&want)player.setVolume(level())}      // lower the music while a Tamil name is spoken
  };
})();

/* ---------- TAP TO OPEN ---------- */
(function(){
  const g=$("#gate");
  if(!g){document.body.classList.remove("gated");MUSIC&&MUSIC.reveal();return}
  const open=()=>{
    try{sessionStorage.setItem("nz-open","1")}catch(e){}
    g.classList.add("open"); document.body.classList.remove("gated"); MUSIC&&MUSIC.start();     // hero animations start now
    setTimeout(()=>g.remove(),1300);
  };
  g.addEventListener("click",open);
  g.focus({preventScroll:true});                                           // so Enter or Space opens it
  addEventListener("keydown",()=>document.body.classList.add("kb"),{once:true});   // focus ring only for keyboard users
})();

/* ---------- DRESS GUIDE, GOOD TO KNOW, PHASE SWITCH ---------- */
$("#dressList").innerHTML=DRESS.map(g=>`<div class="dgrp"><h3>${esc(g.d)}</h3><ul>${g.items.map(i=>`<li><b>${esc(i[0])}</b><span>${esc(i[1])}</span></li>`).join("")}</ul></div>`).join("");
$("#faqList").innerHTML=FAQ.map(q=>`<details><summary>${esc(q[0])}</summary><p>${esc(q[1])}</p></details>`).join("");
document.querySelectorAll("[data-phase]").forEach(el=>{el.hidden=+el.dataset.phase>CONFIG.phase});

/* ---------- REVEAL + NAV HIGHLIGHT ---------- */
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}}),{threshold:.12,rootMargin:"0px 0px -40px 0px"});
document.querySelectorAll(".rv").forEach(el=>io.observe(el));
const secs=["home","events","venue","rsvp"].map(id=>document.getElementById(id));
const links=document.querySelectorAll(".topbar a,.dock a");
const so=new IntersectionObserver(es=>es.forEach(x=>{
  if(x.isIntersecting)links.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#"+x.target.id));
}),{rootMargin:"-45% 0px -50% 0px"});
secs.forEach(s=>so.observe(s));
addEventListener("scroll",()=>$("#topbar").classList.toggle("show",scrollY>innerHeight*.6),{passive:true});

/* ---------- HEARTS + LIVING PORTRAIT ---------- */
const HEARTS=["💖","💕","❤️","💗","💞"];
function popHearts(cx,cy,n){
  for(let i=0;i<n;i++){
    const h=document.createElement("span"); h.className="heart";
    h.textContent=HEARTS[Math.floor(Math.random()*HEARTS.length)];
    h.style.cssText=`left:${cx+(i?18:0)+(n>2?(Math.random()*60-30):0)}px;top:${cy}px;--hx:${Math.random()*50-25}px;animation-delay:${i*.12}s`;
    document.body.appendChild(h); setTimeout(()=>h.remove(),1700);
  }
}
(function(){
  const st=$("#stage"), img=st.querySelector(".couple"), vid=$("#coupleVid");
  if(matchMedia("(prefers-reduced-motion: reduce)").matches){vid.removeAttribute("autoplay");vid.pause();return}
  // gentle tilt that follows the pointer (desktop)
  addEventListener("pointermove",e=>{
    if(e.pointerType==="touch")return;
    const r=st.getBoundingClientRect(), dx=(e.clientX-(r.left+r.width/2))/innerWidth, dy=(e.clientY-(r.top+r.height/2))/innerHeight;
    img.style.setProperty("--px",(dx*10).toFixed(1)+"px"); img.style.setProperty("--py",(dy*6).toFixed(1)+"px");
  },{passive:true});
  // tiny hearts drifting up between the couple while they are on screen
  let vis=true; new IntersectionObserver(e=>{vis=e[0].isIntersecting; if(vis){const p=vid.play(); p&&p.catch(()=>{})}else vid.pause()}).observe(st);
  setInterval(()=>{ if(!vis||document.hidden)return;
    const h=document.createElement("span"); h.className="rise"; h.textContent=Math.random()<.5?"♥":"💛";
    h.style.color="#c2395a"; h.style.setProperty("--rx",(Math.random()*50-25)+"px"); st.appendChild(h); setTimeout(()=>h.remove(),3100);
  },2200);
  // tap the couple to shower blessings
  st.addEventListener("click",e=>{ popHearts(e.clientX,e.clientY,5); });
})();

/* ---------- FALLING MARIGOLD PETALS ---------- */
if(!matchMedia("(prefers-reduced-motion: reduce)").matches){
  const box=$("#petals");
  const drop=()=>{
    if(document.hidden)return;
    const p=document.createElement("span"); p.className="petal";
    const s=.6+Math.random()*.9;
    p.style.cssText=`left:${Math.random()*100}vw;transform:scale(${s});--dx:${(Math.random()*160-80)}px;--rot:${Math.random()*720}deg;animation-duration:${9+Math.random()*8}s`;
    box.appendChild(p); setTimeout(()=>p.remove(),18000);
  };
  setInterval(drop,1400); for(let i=0;i<5;i++)setTimeout(drop,i*500);
  box.addEventListener("click",ev=>{
    const p=ev.target.closest(".petal"); if(!p)return;
    const r=p.getBoundingClientRect(); p.remove();
    popHearts(r.left+r.width/2,r.top+r.height/2,Math.random()<.4?2:1);
  });
}

/* ---------- RSVP ---------- */
const qs = new URLSearchParams(location.search);
const TOKEN = (qs.get("g")||"").replace(/[^A-Za-z0-9]/g,"").slice(0,24);       // personal guest token, e.g. ?g=k7x2m9qa
const store = {
  get(k){try{return localStorage.getItem(k)}catch(e){return null}},
  set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
};
const RSVP_ID = TOKEN || (()=>{                                                    // without a token, a random id kept in this browser
  let id=store.get("nz-id");
  if(!id){id="c"+Array.from(crypto.getRandomValues(new Uint8Array(12)),b=>b.toString(16).padStart(2,"0")).join("");store.set("nz-id",id)}
  return id;
})();
const CLOSES = new Date(CONFIG.rsvpCloses);
const isClosed = () => new Date() > CLOSES;
const DAY_LABEL = {1:"Day 1 (Sat, 13 Mar)",2:"Day 2 (Sun, 14 Mar)"};
let guests=2; const out=$("#guests");
const setGuests = n => {guests=Math.max(1,Math.min(15,n));out.textContent=guests};
$("#plus").onclick=()=>setGuests(guests+1);
$("#minus").onclick=()=>setGuests(guests-1);
const toggleMore = () => {$("#more").style.display=document.querySelector("[name=att]:checked").value==="no"?"none":""};
document.querySelectorAll("[name=att]").forEach(r=>r.addEventListener("change",toggleMore));

async function api(method,payload){
  const ctl=new AbortController(), t=setTimeout(()=>ctl.abort(),20000);
  try{
    const res = method==="GET"
      ? await fetch(CONFIG.sheetUrl+"?"+new URLSearchParams(payload),{signal:ctl.signal})
      : await fetch(CONFIG.sheetUrl,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(payload),signal:ctl.signal});
    return await res.json();          // throws if the server did not answer with JSON, so a failed save is never shown as success
  } finally {clearTimeout(t)}
}

function fillForm(r){
  if(r.name)$("#name").value=r.name;
  const yes=r.attending!=="No";
  document.querySelector(`[name=att][value=${yes?"yes":"no"}]`).checked=true;
  if(yes)setGuests(+r.guests||2);
  document.querySelectorAll("[name=day]").forEach(c=>c.checked=!!r["day"+c.value]);
  $("#msg").value=r.message||"";
  toggleMore();
}
function waLink(text){
  const n=String(CONFIG.whatsapp||"").replace(/\D/g,"");
  return n?`https://wa.me/${n}?text=${encodeURIComponent(text)}`:"";
}
function showDone(r,justSent){
  const yes=r.attending!=="No";
  const days=[1,2].filter(d=>r["day"+d]).map(d=>DAY_LABEL[d]).join(" and ");
  const wa=waLink(`🙏 Namaste! This is ${r.name}. ${yes?"We will attend ("+(+r.guests)+" guest(s), "+days+").":"We are sorry we cannot attend."}`);
  $("#rsvpDone").innerHTML=`<div style="font-size:2.6rem">${yes?"🎉":"💌"}</div>
    <h3>${yes?"Thank you, "+esc(r.name)+"!":"Thank you for letting us know"}</h3>
    <p>${yes?`We have noted <b>${+r.guests} guest${+r.guests>1?"s":""}</b> for <b>${esc(days)}</b>. We can't wait to celebrate with you.`:"We'll miss you, and we're grateful for your blessings."}</p>
    ${r.message?`<p class="mine"><em>“${esc(r.message)}”</em></p>`:""}
    ${isClosed()?`<p class="note">RSVPs have closed. To change your reply, please contact the family.</p>`:`<button class="btn ghost" id="editRsvp" type="button">✎ Change my reply</button>`}
    ${wa&&isClosed()?`<a class="btn ghost" target="_blank" rel="noopener" href="${wa}">💬 Contact the family</a>`:""}`;
  $("#rsvpDone").hidden=false; $("#rsvpForm").hidden=true;
  const sb=$("#rsvpBtn"); sb.disabled=false; sb.textContent="Update my reply";   // the form is reused when the guest edits
  const eb=$("#editRsvp"); if(eb)eb.onclick=()=>{$("#rsvpDone").hidden=true;$("#rsvpForm").hidden=false;$("#name").focus()};
  if(justSent){popHearts(innerWidth/2,innerHeight/2,5);$("#rsvpDone").scrollIntoView({block:"center",behavior:"smooth"})}
}
function showClosed(){
  const wa=waLink("🙏 Namaste! I would like to reply to Nivedita & Zeel's wedding invitation.");
  $("#rsvpForm").hidden=true;
  $("#rsvpDone").innerHTML=`<div style="font-size:2.2rem">🙏</div><h3>RSVPs have closed</h3>
    <p>Replies closed on 10 January 2027. If you still wish to join us, please contact the family.</p>
    ${wa?`<a class="btn ghost" target="_blank" rel="noopener" href="${wa}">💬 Contact the family</a>`:""}`;
  $("#rsvpDone").hidden=false;
}
$("#rsvpDeadline").textContent=isClosed()?"RSVPs closed on 10 January 2027":"Kindly reply by 10 January 2027";

$("#rsvpForm").addEventListener("submit",async ev=>{
  ev.preventDefault();
  if(isClosed()){showClosed();return}
  const name=$("#name").value.trim();
  if(!name){$("#name").focus();toast("Please enter your name");return}
  const yes=document.querySelector("[name=att]:checked").value==="yes";
  const days=[...document.querySelectorAll("[name=day]:checked")].map(x=>+x.value);
  if(yes&&!days.length){toast("Please pick at least one day");return}
  const rec={id:RSVP_ID,token:TOKEN,version:VERSION,name,attending:yes?"Yes":"No",guests:yes?guests:0,
             day1:yes&&days.includes(1),day2:yes&&days.includes(2),message:$("#msg").value.trim(),
             website:$("#website").value};
  if(!CONFIG.sheetUrl){toast("RSVP is not available yet");return}
  const btn=$("#rsvpBtn"), label=btn.textContent; btn.disabled=true; btn.textContent="Sending…";
  try{
    const res=await api("POST",rec);
    if(res&&res.ok){store.set("nz-sent","1");showDone(rec,true);return}
    if(res&&res.error==="closed"){showClosed();return}
    toast((res&&res.error)||"Couldn't save your reply. Please try again.");
  }catch(e){
    toast("Couldn't send. Please check your internet and try again.");
  }
  btn.disabled=false; btn.textContent=label;
});

/* greeting + existing reply (looked up by personal token, or by the id kept in this browser) */
(async function(){
  const g=qs.get("guest");
  if(g){const n=g.slice(0,60); $("#guest").textContent="Dear "+n; if(!$("#name").value)$("#name").value=n}
  if(!CONFIG.sheetUrl||!(TOKEN||store.get("nz-sent"))){ if(isClosed())showClosed(); return }
  try{
    const res=await api("GET",{action:"lookup",id:RSVP_ID});
    if(!res||!res.ok){ if(isClosed())showClosed(); return }
    if(res.guest&&res.guest.name){ $("#guest").textContent="Dear "+res.guest.name; $("#name").value=res.guest.name; if(res.guest.party)setGuests(+res.guest.party) }
    if(res.rsvp){ fillForm(res.rsvp); showDone(res.rsvp,false) }
    else if(isClosed())showClosed();
  }catch(e){ if(isClosed())showClosed() }
})();

/* ---------- SHARE ---------- */
$("#share").onclick=async()=>{
  const data={title:"Nivedita & Zeel — Wedding Invitation",text:"You're invited to Nivedita & Zeel's wedding · 13–14 March 2027 · Kings Resort, Virpur",url:location.href.split("?")[0]};
  if(navigator.share){try{await navigator.share(data)}catch(e){}}
  else{try{await navigator.clipboard.writeText(data.url);toast("Link copied 🔗")}catch(e){toast(data.url)}}
};
