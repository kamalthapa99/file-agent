#!/usr/bin/env python3
"""
File Agent – Local Server
Run:  python server.py
Then open: http://localhost:8765
"""
import http.server, json, urllib.request, urllib.error, os, sys

PORT = 8765

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>File Agent</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono&display=swap');
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  :root{--bg:#0f0f13;--sur:#16161d;--sur2:#1e1e28;--bdr:#2a2a38;--bdr2:#3a3a50;--tx:#e8e8f2;--mt:#6b6b8a;--ht:#3a3a55;--ac:#7c6bff;--ac2:#ff6b9d;--gr:#4dffa0;--r:10px;--rl:14px}
  body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--tx);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px}
  #app{width:100%;max-width:820px;background:var(--sur);border:1px solid var(--bdr);border-radius:var(--rl);display:flex;flex-direction:column;height:90vh;max-height:740px;overflow:hidden;box-shadow:0 24px 80px rgba(0,0,0,.6)}
  .hdr{display:flex;align-items:center;justify-content:space-between;padding:13px 20px;border-bottom:1px solid var(--bdr);gap:10px;flex-wrap:wrap}
  .logo{display:flex;align-items:center;gap:10px}
  .logo-ico{width:30px;height:30px;border-radius:8px;background:linear-gradient(135deg,var(--ac),var(--ac2));display:flex;align-items:center;justify-content:center;font-size:14px;flex-shrink:0}
  .logo-name{font-size:15px;font-weight:600}
  .logo-tag{font-size:10px;color:var(--mt);margin-top:1px}
  .hdr-r{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  select{background:var(--sur2);border:1px solid var(--bdr);border-radius:8px;color:var(--tx);font-size:11px;padding:5px 10px;cursor:pointer;outline:none;font-family:'Inter',sans-serif;max-width:220px}
  .pill{display:flex;align-items:center;gap:5px;font-size:10px;color:var(--mt);background:var(--sur2);border:1px solid var(--bdr);border-radius:99px;padding:4px 10px;white-space:nowrap}
  .dot{width:6px;height:6px;border-radius:50%;background:var(--gr);box-shadow:0 0 6px var(--gr);animation:pulse 2s infinite}
  /* Setup */
  #setup{display:flex;flex-direction:column;align-items:center;justify-content:center;flex:1;padding:32px 24px;text-align:center;animation:fadeUp .4s ease}
  #setup.gone{display:none}
  .setup-card{background:var(--sur2);border:1px solid var(--bdr);border-radius:var(--rl);padding:28px;width:100%;max-width:480px;text-align:left}
  .setup-title{font-size:18px;font-weight:600;margin-bottom:6px}
  .setup-title span{background:linear-gradient(90deg,var(--ac),var(--ac2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
  .setup-sub{font-size:12px;color:var(--mt);line-height:1.7;margin-bottom:20px}
  .setup-sub a{color:var(--ac);text-decoration:none}.setup-sub a:hover{text-decoration:underline}
  .steps{display:flex;flex-direction:column;gap:10px;margin-bottom:20px}
  .step{display:flex;align-items:flex-start;gap:10px;font-size:12px;color:var(--mt);line-height:1.6}
  .snum{width:20px;height:20px;border-radius:50%;background:rgba(124,107,255,.2);color:var(--ac);font-size:10px;font-weight:600;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:1px}
  .key-row{display:flex;gap:8px}
  .key-inp{flex:1;background:var(--bg);border:1px solid var(--bdr2);border-radius:8px;color:var(--tx);font-size:12px;padding:9px 13px;outline:none;font-family:'JetBrains Mono',monospace}
  .key-inp:focus{border-color:var(--ac)}
  .key-inp::placeholder{color:var(--ht);font-family:'Inter',sans-serif}
  .btn{padding:9px 18px;border-radius:8px;border:none;background:var(--ac);color:#fff;font-size:12px;font-weight:500;cursor:pointer;font-family:'Inter',sans-serif;white-space:nowrap;transition:background .15s}
  .btn:hover{background:#9283ff}
  .note{font-size:10px;color:var(--ht);margin-top:12px;line-height:1.6}
  /* Tabs */
  .tabs{display:flex;border-bottom:1px solid var(--bdr)}
  .tab{flex:1;padding:10px;background:none;border:none;border-bottom:2px solid transparent;color:var(--mt);font-size:12px;font-weight:500;cursor:pointer;font-family:'Inter',sans-serif;transition:color .15s}
  .tab.on{border-bottom-color:var(--ac);color:var(--tx)}
  .pnl{display:none;flex:1;flex-direction:column;overflow:hidden}
  .pnl.on{display:flex}
  /* Files */
  .dz{margin:16px;border:1.5px dashed var(--bdr2);border-radius:var(--rl);padding:28px 20px;text-align:center;cursor:pointer;transition:all .2s}
  .dz:hover,.dz.over{border-color:var(--ac);background:rgba(124,107,255,.05)}
  .dz h3{font-size:13px;font-weight:600;margin-bottom:4px}
  .dz p{font-size:11px;color:var(--mt)}
  .badges{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin-top:10px}
  .badge{font-size:9px;padding:2px 7px;border-radius:4px;border:1px solid var(--bdr);color:var(--mt)}
  .flist{flex:1;overflow-y:auto;padding:0 14px 14px}
  .fi{display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:var(--r);border:1px solid var(--bdr);background:var(--sur2);margin-bottom:6px}
  .fi-ico{font-size:20px;flex-shrink:0}
  .fi-meta{flex:1;min-width:0}
  .fi-name{font-size:12px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .fi-info{font-size:10px;color:var(--mt);margin-top:2px}
  .fi-del{background:none;border:none;color:var(--mt);cursor:pointer;font-size:18px;padding:0 4px;line-height:1}
  .fi-del:hover{color:var(--ac2)}
  .nofiles{text-align:center;color:var(--mt);font-size:12px;padding:24px}
  /* Chat */
  .msgs{flex:1;overflow-y:auto;padding:18px 20px;display:flex;flex-direction:column;gap:14px}
  .welcome{display:flex;flex-direction:column;align-items:center;text-align:center;padding:14px 0;animation:fadeUp .4s ease}
  .welcome h2{font-size:19px;font-weight:600;margin-bottom:5px}
  .welcome h2 span{background:linear-gradient(90deg,var(--ac),var(--ac2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
  .welcome p{font-size:12px;color:var(--mt);line-height:1.7;margin-bottom:18px;max-width:340px}
  .sug-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%;max-width:520px}
  .sug{background:var(--sur2);border:1px solid var(--bdr);border-radius:var(--r);padding:11px 12px;font-size:11px;text-align:left;cursor:pointer;color:var(--mt);line-height:1.5;font-family:'Inter',sans-serif;transition:all .15s}
  .sug:hover{border-color:var(--ac);color:var(--tx);background:rgba(124,107,255,.06)}
  .sug .si{font-size:15px;display:block;margin-bottom:4px}
  .msg{max-width:86%;animation:fadeUp .2s ease}
  .msg.u{align-self:flex-end}.msg.a{align-self:flex-start}
  .mw{font-size:10px;color:var(--mt);margin-bottom:4px;letter-spacing:.08em;font-weight:500}
  .msg.u .mw{text-align:right}
  .mb{padding:11px 15px;border-radius:var(--rl);font-size:13px;line-height:1.7;border:1px solid var(--bdr)}
  .msg.u .mb{background:rgba(124,107,255,.12);border-color:rgba(124,107,255,.28);border-bottom-right-radius:4px}
  .msg.a .mb{background:var(--sur2);border-bottom-left-radius:4px}
  .think{display:flex;gap:5px;align-items:center;padding:4px 0}
  .td{width:6px;height:6px;border-radius:50%;background:var(--mt);animation:think 1.2s infinite}
  .td:nth-child(2){animation-delay:.2s}.td:nth-child(3){animation-delay:.4s}
  .cur{display:inline-block;width:2px;height:14px;background:var(--ac);animation:blink .7s infinite;vertical-align:middle;margin-left:2px;border-radius:1px}
  .mb h1,.mb h2,.mb h3{font-size:13px;font-weight:600;margin:10px 0 4px}
  .mb ul,.mb ol{padding-left:18px;margin:6px 0}.mb li{margin-bottom:3px}
  .mb code{font-family:'JetBrains Mono',monospace;background:rgba(124,107,255,.12);padding:1px 5px;border-radius:4px;font-size:11px;color:var(--ac)}
  .mb pre{background:var(--bg);border:1px solid var(--bdr);padding:10px 12px;border-radius:8px;overflow-x:auto;margin:8px 0;font-size:11px}
  .mb strong{font-weight:600}.mb p{margin-bottom:5px}.mb p:last-child{margin-bottom:0}
  .mb table{width:100%;border-collapse:collapse;font-size:11px;margin:8px 0}
  .mb th,.mb td{border:1px solid var(--bdr);padding:5px 9px;text-align:left}
  .mb th{background:var(--sur);font-weight:600}
  .err-box{padding:10px 14px;border-radius:var(--r);background:rgba(255,107,157,.1);border:1px solid rgba(255,107,157,.25);color:var(--ac2);font-size:12px;line-height:1.6}
  .inp-row{border-top:1px solid var(--bdr);padding:12px 14px 16px;display:flex;gap:10px;align-items:flex-end}
  .inp-wrap{flex:1;background:var(--sur2);border:1px solid var(--bdr);border-radius:var(--rl);padding:9px 13px;transition:border-color .2s}
  .inp-wrap:focus-within{border-color:rgba(124,107,255,.4)}
  textarea{width:100%;background:transparent;border:none;outline:none;color:var(--tx);font-family:'Inter',sans-serif;font-size:13px;line-height:1.55;min-height:20px;max-height:100px;resize:none;overflow-y:auto}
  textarea::placeholder{color:var(--ht)}
  .sbtn{width:40px;height:40px;border-radius:var(--r);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:17px;flex-shrink:0;background:var(--ac);color:#fff;transition:background .15s}
  .sbtn:hover{background:#9283ff}
  .sbtn:disabled{background:var(--sur2);color:var(--mt);cursor:not-allowed}
  .chg{font-size:11px;color:var(--mt);background:none;border:1px solid var(--bdr);border-radius:7px;padding:3px 10px;cursor:pointer;font-family:'Inter',sans-serif}
  .chg:hover{color:var(--tx)}
  ::-webkit-scrollbar{width:3px}::-webkit-scrollbar-thumb{background:var(--bdr);border-radius:99px}
  @keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}
  @keyframes think{0%,60%,100%{transform:translateY(0);opacity:.35}30%{transform:translateY(-5px);opacity:1}}
  @keyframes fadeUp{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
  @keyframes blink{0%,50%{opacity:1}51%,100%{opacity:0}}
</style>
</head>
<body>
<div id="app">
  <div class="hdr">
    <div class="logo">
      <div class="logo-ico">🤖</div>
      <div><div class="logo-name">DATA ANALYST</div><div class="logo-tag">Free AI · Local server</div></div>
    </div>
    <div class="hdr-r">
      <select id="mdl">
        <option value="openrouter/free">⚡ Auto (best free model)</option>
        <option value="meta-llama/llama-3.3-70b-instruct:free">Llama 3.3 70B ✦free</option>
        <option value="meta-llama/llama-3.1-8b-instruct:free">Llama 3.1 8B ✦free</option>
        <option value="google/gemma-3-27b-it:free">Gemma 3 27B ✦free</option>
        <option value="google/gemma-3-12b-it:free">Gemma 3 12B ✦free</option>
        <option value="mistralai/mistral-7b-instruct:free">Mistral 7B ✦free</option>
        <option value="qwen/qwen3-8b:free">Qwen3 8B ✦free</option>
        <option value="qwen/qwen-2.5-72b-instruct:free">Qwen 2.5 72B ✦free</option>
      </select>
      <div class="pill"><div class="dot"></div><span>FREE</span></div>
      <button class="chg" id="chg-btn" onclick="showSetup()" style="display:none">Change key</button>
    </div>
  </div>

  <!-- Setup -->
  <div id="setup">
    <div class="setup-card">
      <div class="setup-title">Connect a <span>Free AI</span> key</div>
      <div class="setup-sub">
        Get a free OpenRouter key — no credit card ever needed.<br/>
        Sign up at <a href="https://openrouter.ai" target="_blank">openrouter.ai</a> → Avatar → Keys → Create Key.
      </div>
      <div class="steps">
        <div class="step"><div class="snum">1</div><span>Go to <a href="https://openrouter.ai" target="_blank" style="color:var(--ac)">openrouter.ai</a> and create a free account</span></div>
        <div class="step"><div class="snum">2</div><span>Click your avatar → <strong>Keys</strong> → <strong>Create Key</strong></span></div>
        <div class="step"><div class="snum">3</div><span>Paste the key below (starts with <code style="color:var(--ac);font-family:monospace">sk-or-</code>)</span></div>
      </div>
      <div class="key-row">
        <input class="key-inp" type="password" id="key-inp" placeholder="sk-or-v1-…" autocomplete="off"/>
        <button class="btn" onclick="saveKey()">Connect →</button>
      </div>
      <div class="note">Key is saved in localStorage and sent only to your local server (never exposed to the browser directly).</div>
    </div>
  </div>

  <!-- Main -->
  <div id="main-ui" style="display:none;flex:1;flex-direction:column;overflow:hidden">
    <div class="tabs">
      <button class="tab on" id="t-chat" onclick="swTab('chat')">Chat</button>
      <button class="tab" id="t-files" onclick="swTab('files')">Files (<span id="fcount">0</span>)</button>
    </div>

    <div class="pnl" id="p-files">
      <div class="dz" id="dz" onclick="document.getElementById('fi').click()">
        <input type="file" id="fi" multiple style="display:none" accept=".pdf,.csv,.xlsx,.txt,.json,.png,.jpg,.jpeg,.gif,.webp,.md" onchange="addFiles(this.files)"/>
        <div style="font-size:26px;margin-bottom:8px">⬆</div>
        <h3>Drop files here or click to browse</h3>
        <p>CSV · PDF · Excel · Text · JSON · Images</p>
        <div class="badges">
          <span class="badge">PDF</span><span class="badge">CSV</span><span class="badge">XLSX</span>
          <span class="badge">TXT</span><span class="badge">JSON</span><span class="badge">IMG</span>
        </div>
      </div>
      <div class="flist" id="flist"><div class="nofiles">No files yet.</div></div>
    </div>

    <div class="pnl on" id="p-chat">
      <div class="msgs" id="msgs">
        <div class="welcome" id="wel">
          <h2>Your <span>Free File Agent</span></h2>
          <p>Upload files in the Files tab, then ask anything — summarize, analyze, extract, or transform.</p>
          <div class="sug-grid">
            <button class="sug" onclick="qs(this)"><span class="si">📄</span>Summarize the file and list key points</button>
            <button class="sug" onclick="qs(this)"><span class="si">📊</span>Analyze the data and find patterns</button>
            <button class="sug" onclick="qs(this)"><span class="si">🔍</span>Extract all important information</button>
            <button class="sug" onclick="qs(this)"><span class="si">✏️</span>Reformat as a clean structured report</button>
          </div>
        </div>
      </div>
      <div class="inp-row">
        <div class="inp-wrap">
          <textarea id="inp" rows="1" placeholder="Ask anything about your files…" onkeydown="onK(event)" oninput="grow(this)"></textarea>
        </div>
        <button class="sbtn" id="sbtn" onclick="doSend()">↑</button>
      </div>
    </div>
  </div>
</div>

<script>
const S={files:[],busy:false,history:[],apiKey:''};
const $=id=>document.getElementById(id);

window.addEventListener('DOMContentLoaded',()=>{
  const k=localStorage.getItem('or_key');
  if(k){S.apiKey=k;activateApp();}
  $('key-inp').addEventListener('keydown',e=>{if(e.key==='Enter')saveKey();});
});

function saveKey(){
  const k=$('key-inp').value.trim();
  if(!k.startsWith('sk-')){$('key-inp').style.borderColor='var(--ac2)';$('key-inp').placeholder='Must start with sk-or-  …try again';return;}
  S.apiKey=k;localStorage.setItem('or_key',k);activateApp();
}
function activateApp(){
  $('setup').classList.add('gone');
  $('main-ui').style.display='flex';
  $('chg-btn').style.display='block';
  const dz=$('dz');
  dz.addEventListener('dragover',e=>{e.preventDefault();dz.classList.add('over')});
  dz.addEventListener('dragleave',()=>dz.classList.remove('over'));
  dz.addEventListener('drop',e=>{e.preventDefault();dz.classList.remove('over');addFiles(e.dataTransfer.files)});
}
function showSetup(){$('setup').classList.remove('gone');$('main-ui').style.display='none';}

const fmtSz=b=>b<1024?b+' B':b<1048576?(b/1024).toFixed(1)+' KB':(b/1048576).toFixed(1)+' MB';
const gtype=n=>{const e=n.split('.').pop().toLowerCase();return['csv','xlsx','xls'].includes(e)?'csv':e==='pdf'?'pdf':['png','jpg','jpeg','gif','webp'].includes(e)?'image':'txt';};
const emo=t=>({pdf:'📄',csv:'📊',image:'🖼️',txt:'📝',other:'📁'}[t]||'📁');
function grow(el){el.style.height='auto';el.style.height=Math.min(el.scrollHeight,100)+'px';}
function onK(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();doSend();}}
function qs(el){$('inp').value=el.innerText.replace(/^./,'').trim();doSend();}
function scrollBot(){const c=$('msgs');c.scrollTop=c.scrollHeight;}

function swTab(t){['chat','files'].forEach(id=>{$('t-'+id).classList.toggle('on',id===t);$('p-'+id).classList.toggle('on',id===t);});}

function addFiles(raw){
  [...raw].forEach(file=>{
    const r=new FileReader();r.readAsText(file);
    r.onload=()=>{
      let t=r.result;if(t.length>80000)t=t.slice(0,80000)+'\n[truncated]';
      S.files.push({name:file.name,size:file.size,type:gtype(file.name),text:t});renderFiles();
    };
  });
  setTimeout(()=>swTab('chat'),300);
}
function renderFiles(){
  $('fcount').textContent=S.files.length;
  const el=$('flist');
  if(!S.files.length){el.innerHTML='<div class="nofiles">No files yet.</div>';return;}
  el.innerHTML=S.files.map((f,i)=>`<div class="fi"><div class="fi-ico">${emo(f.type)}</div><div class="fi-meta"><div class="fi-name" title="${f.name}">${f.name}</div><div class="fi-info">${fmtSz(f.size)} · ${f.type.toUpperCase()}</div></div><button class="fi-del" onclick="delFile(${i})">×</button></div>`).join('');
}
function delFile(i){S.files.splice(i,1);renderFiles();}

function addMsg(role,html,id){
  $('wel')?.remove();
  const box=$('msgs'),d=document.createElement('div');
  d.className=`msg ${role==='user'?'u':'a'}`;if(id)d.id=id;
  d.innerHTML=`<div class="mw">${role==='user'?'YOU':'AGENT'}</div><div class="mb">${html}</div>`;
  box.appendChild(d);scrollBot();return d;
}
function showThink(){
  const box=$('msgs'),d=document.createElement('div');d.className='msg a';d.id='think';
  d.innerHTML='<div class="mw">AGENT</div><div class="mb"><div class="think"><div class="td"></div><div class="td"></div><div class="td"></div></div></div>';
  box.appendChild(d);scrollBot();
}
function hideThink(){$('think')?.remove();}

function md(raw){
  const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const inl=s=>s.replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*([^*]+)\*/g,'<em>$1</em>');
  const lines=raw.split('\n');let out='',code=false,buf=[];
  for(let i=0;i<lines.length;i++){
    const l=lines[i];
    if(l.startsWith('```')){if(!code){code=true;buf=[];}else{out+=`<pre><code>${esc(buf.join('\n'))}</code></pre>`;code=false;}continue;}
    if(code){buf.push(l);continue;}
    const e=esc(l);
    if(l.startsWith('### '))out+=`<h3>${inl(e.slice(4))}</h3>`;
    else if(l.startsWith('## '))out+=`<h2>${inl(e.slice(3))}</h2>`;
    else if(l.startsWith('# '))out+=`<h1>${inl(e.slice(2))}</h1>`;
    else if(l.startsWith('- ')||l.startsWith('* '))out+=`<li>${inl(e.slice(2))}</li>`;
    else if(/^\d+\. /.test(l))out+=`<li>${inl(e.replace(/^\d+\. /,''))}</li>`;
    else if(l.trim()==='')out+='<br/>';
    else out+=`<p>${inl(e)}</p>`;
  }
  return out.replace(/(<li>[\s\S]*?<\/li>\s*)+/g,m=>`<ul>${m}</ul>`);
}

function buildPrompt(txt){
  if(!S.files.length)return txt;
  let ctx='';
  S.files.forEach(f=>{ctx+=`=== FILE: "${f.name}" (${f.type.toUpperCase()}) ===\n${f.text}\n=== END ===\n\n`;});
  return `Files provided:\n\n${ctx}Question: ${txt}`;
}

async function doSend(){
  const inp=$('inp');const txt=inp.value.trim();
  if(!txt||S.busy)return;
  inp.value='';inp.style.height='auto';
  S.busy=true;$('sbtn').disabled=true;
  addMsg('user',txt.replace(/\n/g,'<br/>'));
  S.history.push({role:'user',content:buildPrompt(txt)});
  showThink();
  try{
    // Call local proxy — no CORS issues
    const res=await fetch('/api/chat',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({
        key:S.apiKey,
        model:$('mdl').value,
        messages:[
          {role:'system',content:'You are FileAgent, a powerful AI that analyzes files. When file content is provided, read it carefully and use it to answer. Use markdown for structure. Be thorough and accurate.'},
          ...S.history
        ]
      })
    });
    if(!res.ok){const e=await res.json().catch(()=>({}));throw new Error(e.error||`HTTP ${res.status}`);}
    const reader=res.body.getReader();const dec=new TextDecoder();
    hideThink();
    const msgEl=addMsg('agent','<span class="cur"></span>','sm');
    const bubble=msgEl.querySelector('.mb');
    let full='',buf='';
    while(true){
      const{done,value}=await reader.read();if(done)break;
      buf+=dec.decode(value,{stream:true});
      const lines=buf.split('\n');buf=lines.pop()??'';
      for(const line of lines){
        if(!line.startsWith('data: '))continue;
        const d=line.slice(6).trim();if(d==='[DONE]')continue;
        try{const j=JSON.parse(d);const c=j.choices?.[0]?.delta?.content;if(c){full+=c;bubble.innerHTML=md(full)+'<span class="cur"></span>';scrollBot();}}catch{}
      }
    }
    bubble.innerHTML=md(full||'(empty response — try a different model)');
    msgEl.id='';S.history.push({role:'assistant',content:full});
  }catch(err){
    hideThink();
    const el=addMsg('agent','');
    el.querySelector('.mb').innerHTML=`<div class="err-box">⚠ ${err.message}</div>`;
    S.history.pop();
  }
  S.busy=false;$('sbtn').disabled=false;
}
</script>
</body>
</html>"""

class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"  {args[0]} {args[1]}")

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode())

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_response(404); self.end_headers(); return

        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        api_key = body.get("key", "")
        model   = body.get("model", "openrouter/free")
        messages = body.get("messages", [])

        if not api_key:
            self._json_error(400, "No API key provided"); return

        payload = json.dumps({
            "model": model,
            "messages": messages,
            "stream": True,
            "max_tokens": 2048
        }).encode()

        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
                "HTTP-Referer": "http://localhost:8765",
                "X-Title": "File Agent",
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req) as resp:
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                while True:
                    chunk = resp.read(512)
                    if not chunk: break
                    self.wfile.write(chunk)
                    self.wfile.flush()
        except urllib.error.HTTPError as e:
            err_body = e.read().decode()
            try:
                msg = json.loads(err_body).get("error", {}).get("message", err_body)
            except:
                msg = err_body
            self._json_error(e.code, msg)
        except Exception as e:
            self._json_error(500, str(e))

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def _json_error(self, code, msg):
        body = json.dumps({"error": msg}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = http.server.HTTPServer(("localhost", PORT), Handler)
    print(f"\n{'='*40}")
    print(f"  File Agent running!")
    print(f"  Open → http://localhost:{PORT}")
    print(f"{'='*40}\n")
    print("  Press Ctrl+C to stop.\n")
    try:
        # Auto-open browser
        import webbrowser, threading
        threading.Timer(0.5, lambda: webbrowser.open(f"http://localhost:{PORT}")).start()
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
        sys.exit(0)
