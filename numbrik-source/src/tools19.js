{id:'qr',cat:'Converters',name:'QR code generator',kw:'qr code generator free qr code maker create qr code url link website wifi qr code email phone sms vcard contact png svg download no sign up never expires static qr code',desc:'Free QR codes for links, Wi-Fi, contacts and more. PNG or SVG, never expire.',
 state:{t:'url',ec:'M'},
 lib(cb){if(window.qrcode)return cb();if(this._l){this._l.push(cb);return}this._l=[cb];const s=document.createElement('script');s.src='/assets/vendor/qrcode.js';s.onload=()=>{qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];const l=this._l;this._l=null;l.forEach(f=>f())};s.onerror=()=>{this._l=null;const o=$('#out');if(o)o.innerHTML='<p class="hint">The QR library could not load. Check your connection and reload the page.</p>'};document.head.appendChild(s)},
 esc(x){return String(x).replace(/([\\;,:"])/g,'\\$1')},
 h(x){return String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))},
 tf(id,label,val,ph,type){return `<div class="field"><label for="${id}">${label}</label><input id="${id}" type="${type||'text'}" value="${this.h(val)}" placeholder="${this.h(ph||'')}" autocomplete="off"></div>`},
 render(){const s=this.state,t=s.t;let f='';
  if(t==='url')f=`<div class="field"><label for="qru">Website link or any text</label><textarea id="qru" rows="2" placeholder="https://example.com">https://numbrik.com/</textarea></div>`;
  else if(t==='wifi')f=`<div class="row">${this.tf('qrs','Network name (SSID)','MyHomeWiFi')}${this.tf('qrp','Password','','Leave empty for an open network')}</div><div class="row"><div class="field"><label for="qre">Security</label><select id="qre"><option value="WPA">WPA / WPA2 / WPA3</option><option value="WEP">WEP</option><option value="nopass">None (open)</option></select></div><div class="field"><label for="qrhd">Hidden network</label><select id="qrhd"><option value="false">No</option><option value="true">Yes</option></select></div></div>`;
  else if(t==='email')f=`${this.tf('qrm','Email address','hello@example.com','','email')}<div class="row">${this.tf('qrsu','Subject (optional)','')}${this.tf('qrb','Message (optional)','')}</div>`;
  else if(t==='tel')f=this.tf('qrn','Phone number, with country code','+1 555 123 4567','','tel');
  else if(t==='sms')f=`<div class="row">${this.tf('qrn','Phone number, with country code','+1 555 123 4567','','tel')}${this.tf('qrb','Message (optional)','')}</div>`;
  else f=`<div class="row">${this.tf('qrf','First name','Alex')}${this.tf('qrl','Last name','Morgan')}</div><div class="row">${this.tf('qrn','Phone','+1 555 123 4567','','tel')}${this.tf('qrm','Email','alex@example.com','','email')}</div><div class="row">${this.tf('qro','Company (optional)','')}${this.tf('qrw','Website (optional)','')}</div>`;
  return `<div class="inputs"><div class="row">${seg('qrt',[['url','Link / text'],['wifi','Wi-Fi'],['email','Email'],['tel','Phone'],['sms','SMS'],['vcard','Contact card']],t)}</div>${f}
  <div class="row"><div class="field"><label for="qrfg">QR colour</label><input id="qrfg" type="color" value="#111111"></div><div class="field"><label for="qrbg">Background</label><input id="qrbg" type="color" value="#ffffff"></div>
  <div class="field"><label for="qrz">Size</label><select id="qrz"><option value="256">256 px</option><option value="512" selected>512 px</option><option value="1024">1024 px (print)</option></select></div>
  <div class="field"><label for="qrec">Error correction</label><select id="qrec"><option value="L">Low (7%)</option><option value="M" selected>Medium (15%)</option><option value="Q">High (25%)</option><option value="H">Highest (30%)</option></select></div></div>
  <p class="hint">Made in your browser: nothing you type is uploaded or stored. These are static QR codes, so they never expire and don't track scans.</p></div><div class="result" id="out"></div>`},
 data(){const t=this.state.t,g=id=>{const e=document.getElementById(id);return e?e.value.trim():''};
  if(t==='url'){let x=g('qru');if(/^(www\.)?[a-z0-9-]+(\.[a-z0-9-]+)+(\/\S*)?$/i.test(x)&&!/\s/.test(x))x='https://'+x;return x}
  if(t==='wifi'){const e=g('qre'),p=g('qrp');return `WIFI:T:${e};S:${this.esc(g('qrs'))};${e==='nopass'?'':'P:'+this.esc(p)+';'}${g('qrhd')==='true'?'H:true;':''};`}
  if(t==='email'){const q=[];if(g('qrsu'))q.push('subject='+encodeURIComponent(g('qrsu')));if(g('qrb'))q.push('body='+encodeURIComponent(g('qrb')));return g('qrm')?'mailto:'+g('qrm')+(q.length?'?'+q.join('&'):''):''}
  if(t==='tel')return g('qrn')?'tel:'+g('qrn').replace(/[^\d+]/g,''):'';
  if(t==='sms')return g('qrn')?'SMSTO:'+g('qrn').replace(/[^\d+]/g,'')+':'+g('qrb'):'';
  const v=x=>x.replace(/([\\;,])/g,'\\$1').replace(/\n/g,'\\n');if(!g('qrf')&&!g('qrl'))return'';
  return ['BEGIN:VCARD','VERSION:3.0',`N:${v(g('qrl'))};${v(g('qrf'))};;;`,`FN:${v((g('qrf')+' '+g('qrl')).trim())}`,g('qro')&&`ORG:${v(g('qro'))}`,g('qrn')&&`TEL;TYPE=CELL:${g('qrn')}`,g('qrm')&&`EMAIL:${g('qrm')}`,g('qrw')&&`URL:${g('qrw')}`,'END:VCARD'].filter(Boolean).join('\n')},
 lum(hx){const c=[1,3,5].map(i=>{const v=parseInt(hx.substr(i,2),16)/255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*c[0]+.7152*c[1]+.0722*c[2]},
 calc(){const o=$('#out'),d=this.data();
  if(!d){o.innerHTML='<span class="label">QR code</span><p class="hint">Fill in the details above to make your QR code.</p>';return''}
  if(!window.qrcode){o.innerHTML='<span class="label">QR code</span><p class="hint">Loading…</p>';this.lib(()=>update());return''}
  let q;try{q=qrcode(0,$('#qrec').value);q.addData(d);q.make()}catch(e){o.innerHTML='<span class="label">QR code</span><p class="hint">That\'s too much text for one QR code. Shorten it or choose a lower error correction level.</p>';return''}
  const n=q.getModuleCount(),m=4,size=+$('#qrz').value,sc=Math.max(1,Math.floor(size/(n+2*m))),px=sc*(n+2*m),fg=$('#qrfg').value,bg=$('#qrbg').value;
  const L1=this.lum(fg),L2=this.lum(bg),cr=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05),inv=L1>L2;
  o.innerHTML=`<span class="label">Your QR code</span><div class="qrbox"><canvas id="qrc" width="${px}" height="${px}" role="img" aria-label="QR code"></canvas></div>
  <p class="answer">Scan it with your phone camera to test before you print or share it. Version ${(n-17)/4}, ${n}×${n} modules, ${d.length} characters.</p>
  ${cr<4?'<p class="hint"><strong>Low contrast:</strong> some phones may not read this. Use a dark colour on a light background.</p>':''}${inv?'<p class="hint"><strong>Light on dark:</strong> many scanners expect a dark code on a light background.</p>':''}
  <div class="row"><button type="button" class="copy" id="qrpng">Download PNG</button><button type="button" class="copy" id="qrsvg">Download SVG</button></div>`;
  const cv=$('#qrc'),x=cv.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,px,px);x.fillStyle=fg;for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(q.isDark(r,c))x.fillRect((c+m)*sc,(r+m)*sc,sc,sc);
  let p='';for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(q.isDark(r,c))p+=`M${c+m} ${r+m}h1v1h-1z`;
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n+2*m} ${n+2*m}" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="${bg}"/><path d="${p}" fill="${fg}"/></svg>`;
  const dl=(href,name)=>{const a=document.createElement('a');a.href=href;a.download=name;document.body.appendChild(a);a.click();a.remove()};
  $('#qrpng').onclick=()=>dl(cv.toDataURL('image/png'),'qr-code.png');
  $('#qrsvg').onclick=()=>{const u=URL.createObjectURL(new Blob([svg],{type:'image/svg+xml'}));dl(u,'qr-code.svg');setTimeout(()=>URL.revokeObjectURL(u),2000)};
  return ''},
 after(){bindSeg('qrt',x=>{this.state.t=x;open('qr')});this.lib(()=>{})}},
