/* Punch and Mama — original illustrated, articulated scene. */
(function () {
  const host = document.getElementById('punchScene');
  if (!host) return;
  let seed = 1937;
  function random() { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }
  function hairs(id, x, y, w, h, n, colors, direction) {
    let out = '<g clip-path="url(#' + id + ')" fill="none" stroke-linecap="round">';
    for (let i=0;i<n;i++) {
      let a=x+random()*w,b=y+random()*h,l=3+random()*8,dx=direction*l+(random()-.5)*5;
      out+='<path d="M'+a.toFixed(1)+' '+b.toFixed(1)+'q'+(dx*.25).toFixed(1)+' '+(l*.6).toFixed(1)+' '+dx.toFixed(1)+' '+l.toFixed(1)+'" stroke="'+colors[Math.floor(random()*colors.length)]+'" stroke-width="'+(.45+random()*.85).toFixed(1)+'" opacity="'+(.32+random()*.48).toFixed(2)+'"/>';
    }
    return out+'</g>';
  }
  const coat=['#c8a98a','#9f8266','#6b5140','#44372b','#dec4a3'];
  const orange=['#e9a063','#b9572b','#e88a43','#873e23','#d77232'];
  const body='M420 160 C392 170 370 207 369 246 C368 273 385 291 412 294 C449 298 477 268 481 231 C486 204 466 176 448 166Z';
  const head='M408 151 C397 128 407 99 428 85 C451 68 486 72 507 91 C525 106 532 130 522 151 C513 170 492 181 466 181 C441 181 419 170 408 151Z';
  const arm='M407 177 C387 180 375 199 366 221 L348 252 C346 261 352 270 362 272 C373 273 380 259 390 248 L421 211 C430 195 423 181 407 177Z';
  const fore='M467 185 C485 182 496 196 504 211 L522 237 C528 247 522 257 511 260 C498 262 488 247 477 237 L458 217 C448 204 451 190 467 185Z';
  const leg='M0 0 C-14 8 -24 30 -22 47 L-13 75 C-9 84 1 88 12 83 L27 70 C34 60 24 52 17 57 L8 61 L9 36 C18 16 14 5 0 0Z';
  const toyBody='M147 310 C126 313 111 328 110 348 C109 366 124 381 147 385 C172 390 197 380 204 362 C213 338 192 317 173 311Z';
  const toyHead='M108 309 C89 307 74 319 73 337 C71 354 85 368 103 370 C121 371 138 360 140 343 C142 325 129 311 108 309Z';
  host.innerHTML='<svg viewBox="0 0 620 420" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'+
    '<defs>'+
    '<radialGradient id="furBase" cx="35%" cy="20%" r="85%"><stop stop-color="#b79a78"/><stop offset=".48" stop-color="#80664f"/><stop offset="1" stop-color="#46372d"/></radialGradient>'+
    '<radialGradient id="furHead" cx="45%" cy="15%" r="85%"><stop stop-color="#c9aa83"/><stop offset=".52" stop-color="#80674e"/><stop offset="1" stop-color="#49382c"/></radialGradient>'+
    '<radialGradient id="skin" cx="35%" cy="25%" r="85%"><stop stop-color="#f1b6a1"/><stop offset=".58" stop-color="#ce8879"/><stop offset="1" stop-color="#905b53"/></radialGradient>'+
    '<radialGradient id="plush" cx="30%" cy="20%" r="85%"><stop stop-color="#ec9a52"/><stop offset=".55" stop-color="#c56a35"/><stop offset="1" stop-color="#8c4027"/></radialGradient>'+
    '<radialGradient id="eye" cx="35%" cy="26%"><stop stop-color="#b98a50"/><stop offset=".7" stop-color="#63472c"/><stop offset="1" stop-color="#2e231d"/></radialGradient>'+
    '<clipPath id="bodyClip"><path d="'+body+'"/></clipPath><clipPath id="headClip"><path d="'+head+'"/></clipPath>'+
    '<clipPath id="armClip"><path d="'+arm+'"/></clipPath><clipPath id="foreClip"><path d="'+fore+'"/></clipPath>'+
    '<clipPath id="toyClip"><path d="'+toyBody+'"/><path d="'+toyHead+'"/></clipPath>'+
    '<filter id="groundBlur" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="5"/></filter>'+
    '</defs>'+
    '<ellipse cx="430" cy="378" rx="105" ry="10" fill="#5c4030" opacity=".19" filter="url(#groundBlur)"/>'+
    '<ellipse cx="169" cy="389" rx="111" ry="8" fill="#5c4030" opacity=".18" filter="url(#groundBlur)"/>'+
    '<path d="M38 389 Q302 397 581 385" fill="none" stroke="#b59070" stroke-width="1.4" opacity=".45"/>'+
    '<g class="scene-walk">'+
    '<g class="toy-sway">'+
    '<path d="M179 335 Q218 326 251 306 L342 263 Q352 257 357 266 Q361 275 350 282 L264 322 Q226 347 194 356Z" fill="url(#plush)" stroke="#91482b" stroke-width="2"/>'+
    '<path d="M202 337 Q257 310 341 273" fill="none" stroke="#ef9a55" stroke-width="4" stroke-dasharray="2 5" opacity=".75"/>'+
    '<path d="M146 366 Q134 386 117 390 Q105 390 106 382 Q110 369 129 357Z M174 369 Q182 391 204 392 Q218 391 216 382 L195 361Z" fill="url(#plush)" stroke="#95482a" stroke-width="2"/>'+
    '<path d="'+toyBody+'" fill="url(#plush)" stroke="#944a2b" stroke-width="2"/>'+
    '<path d="M134 335 Q116 337 103 354 Q96 365 104 371 Q115 376 128 363 L149 346Z" fill="url(#plush)" stroke="#944a2b" stroke-width="2"/>'+
    '<path d="'+toyHead+'" fill="url(#plush)" stroke="#944a2b" stroke-width="2"/>'+
    hairs('toyClip',72,308,140,80,1100,orange,-.35)+
    '<ellipse cx="100" cy="342" rx="22" ry="19" fill="#dbad78" transform="rotate(-18 100 342)"/>'+
    '<ellipse cx="88" cy="331" rx="6" ry="7" fill="#f1d3a6"/><ellipse cx="110" cy="325" rx="6" ry="7" fill="#f1d3a6"/>'+
    '<circle cx="88" cy="331" r="3.8" fill="#37281f"/><circle cx="110" cy="325" r="3.8" fill="#37281f"/>'+
    '<path d="M92 345 Q101 353 111 340" fill="none" stroke="#865538" stroke-width="2" stroke-linecap="round"/>'+
    '</g>'+
    '<g class="body-bob">'+
    '<g class="leg-back" transform="translate(402 264)"><path d="'+leg+'" fill="url(#furBase)" stroke="#594434" stroke-width="2"/><path d="M0 72 Q8 66 17 68 L30 75 Q34 81 23 84 L5 86 Q-4 83 0 72Z" fill="url(#skin)"/><path d="M12 75 l10 5 M18 72 l10 5" stroke="#9b6256" fill="none" stroke-width="1.5"/></g>'+
    '<g class="leg-front" transform="translate(443 267)"><path d="'+leg+'" fill="url(#furBase)" stroke="#594434" stroke-width="2"/><path d="M0 72 Q8 66 17 68 L30 75 Q34 81 23 84 L5 86 Q-4 83 0 72Z" fill="url(#skin)"/><path d="M12 75 l10 5 M18 72 l10 5" stroke="#9b6256" fill="none" stroke-width="1.5"/></g>'+
    '<path d="'+body+'" fill="url(#furBase)" stroke="#65503d" stroke-width="1.7"/>'+
    hairs('bodyClip',367,160,120,140,1550,coat,.22)+
    '<path d="M448 177 Q465 194 465 221 Q452 240 438 244 Q446 218 434 191Z" fill="#ccb394" opacity=".43"/>'+
    '<path d="'+arm+'" fill="url(#furBase)" stroke="#5e4836" stroke-width="1.5"/>'+
    hairs('armClip',346,176,82,100,800,coat,-.55)+
    '<path d="M356 253 Q346 255 340 265 Q336 272 343 277 L353 281 Q362 280 368 270 L367 259Z" fill="url(#skin)" stroke="#975e50" stroke-width="1.5"/>'+
    '<path d="M342 268 q5 2 9 8 M349 264 q6 3 9 9 M356 262 q5 3 8 7" stroke="#a46c5c" stroke-width="1.4" fill="none" stroke-linecap="round"/>'+
    '<g class="wave-arm"><path d="'+fore+'" fill="url(#furBase)" stroke="#5e4836" stroke-width="1.6"/>'+
    hairs('foreClip',450,182,78,80,650,coat,.55)+
    '<g class="wave-hand"><path d="M510 246 Q520 242 526 248 L537 260 Q541 267 536 270 Q532 273 527 268 L520 262 Q526 272 521 274 Q517 275 513 268 L505 258Z" fill="url(#skin)" stroke="#975e50" stroke-width="1.5"/><path d="M520 252 l12 12 M516 256 l10 12" stroke="#a46c5c" fill="none" stroke-width="1.3" stroke-linecap="round"/></g></g>'+
    '<path d="'+head+'" fill="url(#furHead)" stroke="#644e39" stroke-width="1.8"/>'+
    hairs('headClip',401,73,128,111,1650,coat,.1)+
    '<ellipse cx="419" cy="133" rx="14" ry="19" fill="url(#skin)" stroke="#9e6f5d" stroke-width="2" transform="rotate(-18 419 133)"/>'+
    '<path d="M419 143 Q408 135 417 123 Q426 128 423 138" fill="none" stroke="#a56758" stroke-width="2"/>'+
    '<path d="M474 115 Q488 108 505 118 Q521 126 521 140 L528 151 Q529 161 515 167 Q500 180 483 170 Q469 162 468 146 Q464 127 474 115Z" fill="url(#skin)" stroke="#9e6e58" stroke-width="1.4"/>'+
    '<path d="M473 125 Q481 115 491 123 M499 122 Q507 117 513 125" stroke="#795442" stroke-width="3.5" fill="none" stroke-linecap="round"/>'+
    '<ellipse cx="482" cy="132" rx="9" ry="10" fill="#e4aa91"/><ellipse cx="504" cy="130" rx="8" ry="9" fill="#e4aa91"/>'+
    '<ellipse cx="484" cy="132" rx="6.8" ry="8" fill="url(#eye)"/><ellipse cx="506" cy="130" rx="6" ry="7.5" fill="url(#eye)"/>'+
    '<circle cx="486" cy="129" r="2" fill="#fff1d9"/><circle cx="508" cy="127" r="1.7" fill="#fff1d9"/>'+
    '<path d="M493 134 Q494 142 489 148 Q486 153 495 156 Q508 161 520 154 Q523 150 516 147 L508 137" fill="url(#skin)" stroke="#b87666" stroke-width="1.3"/>'+
    '<ellipse cx="503" cy="150" rx="2.6" ry="1.6" fill="#865349"/><ellipse cx="516" cy="150" rx="2.2" ry="1.6" fill="#865349"/>'+
    '<path d="M491 163 Q504 170 517 159" fill="none" stroke="#8d554d" stroke-width="1.8" stroke-linecap="round"/>'+
    '<path d="M473 144 q3 8 9 12 M477 145 q3 6 7 9" fill="none" stroke="#a16d5e" stroke-width="1" opacity=".7"/>'+
    '</g></g></svg>';
  const button = document.getElementById('waveButton');
  const toggle = document.getElementById('sceneToggle');
  const photo = document.getElementById('punchPhoto');
  const label = document.getElementById('waveStatus');
  let timer;
  function wave() {
    host.classList.remove('is-waving');
    void host.offsetWidth;
    host.classList.add('is-waving');
    if (label) label.textContent = 'Punch waves hello!';
    clearTimeout(timer);
    timer=setTimeout(function(){host.classList.remove('is-waving');if(label)label.textContent='Tap Punch to say hello';},2400);
  }
  if(button) button.addEventListener('click',wave);
  if(toggle) toggle.addEventListener('click',function(){
    const showPhoto=photo.hidden;
    photo.hidden=!showPhoto;
    host.closest('.scene-wrap').hidden=showPhoto;
    toggle.textContent=showPhoto?'Show animation':'Show photograph';
    toggle.setAttribute('aria-pressed',String(!showPhoto));
  });
})();