(function(){
  'use strict';
  var $=function(s,r){return (r||document).querySelector(s)};
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};

  /* phone menu */
  var btn=$('.menu-btn'),dr=$('#drawer');
  if(btn&&dr){
    var setMenu=function(open,focusBtn){
      dr.classList.toggle('open',open);
      btn.setAttribute('aria-expanded',open?'true':'false');
      btn.setAttribute('aria-label',open?'Close menu':'Open menu');
      if(open){dr.removeAttribute('inert')}else{dr.setAttribute('inert','');if(focusBtn)btn.focus()}
    };
    setMenu(false,false);
    btn.addEventListener('click',function(){setMenu(!dr.classList.contains('open'),false)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&dr.classList.contains('open'))setMenu(false,true)});
    $$('a',dr).forEach(function(a){a.addEventListener('click',function(){setMenu(false,false)})});
    window.addEventListener('resize',function(){if(window.innerWidth>=960&&dr.classList.contains('open'))setMenu(false,false)});
  }

  /* hero video: wide screens only (phones get the drawn forest); still for reduced motion */
  (function(){
    var v=$('.hv');if(!v||!window.matchMedia)return;
    if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||!window.matchMedia('(min-width: 821px)').matches)return;
    var w=document.createElement('source');w.src=v.getAttribute('data-webm');w.type='video/webm';
    var m=document.createElement('source');m.src=v.getAttribute('data-mp4');m.type='video/mp4';
    v.appendChild(w);v.appendChild(m);v.load();
    var p=v.play();if(p&&p.catch)p.catch(function(){});
  })();

  /* hero: sun leans a little with the mouse (desktop only; no tilt, no touch) */
  (function(){
    var sf=$('.hero .sunfx');if(!sf)return;
    var mm=window.matchMedia;
    if(!mm||mm('(prefers-reduced-motion: reduce)').matches||!mm('(hover: hover) and (pointer: fine)').matches)return;
    var q=false,x=0,y=0;
    function go(){q=false;sf.style.transform='translate3d('+(x*-18).toFixed(1)+'px,'+(y*-12).toFixed(1)+'px,0)'}
    window.addEventListener('pointermove',function(e){x=e.clientX/innerWidth*2-1;y=e.clientY/innerHeight*2-1;if(!q){q=true;requestAnimationFrame(go)}},{passive:true});
  })();

  /* background life: light dust, static wood grain, pine parallax, scroll fence line.
     Stops for people who ask for less motion. Transforms and opacity only, one rAF per scroll. */
  (function(){
    if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    var body=document.body,W=window,H=document.documentElement;
    var rnd=function(a,b){return a+Math.random()*(b-a)};
    body.classList.add('fx-on');

    var fx=document.createElement('div');fx.className='fx';fx.setAttribute('aria-hidden','true');
    var h='';
    for(var i=0;i<14;i++){
      h+='<i class="sd" style="--x:'+rnd(2,98).toFixed(1)+'%;--s:'+rnd(2.4,4.2).toFixed(1)+'px;--sw:'+rnd(-60,60).toFixed(0)+'px;--d:'+rnd(18,30).toFixed(1)+'s;--dl:-'+rnd(0,28).toFixed(1)+'s"></i>';
    }
    fx.innerHTML=h;body.appendChild(fx);

    var fl=document.createElement('div');fl.className='fenceline';fl.setAttribute('aria-hidden','true');
    fl.innerHTML='<div class="fl-track"><b class="gate"><i></i><i></i></b></div>';
    body.appendChild(fl);var track=fl.firstChild;

    $$('.sec.dark,.deals').forEach(function(s){var g=document.createElement('i');g.className='grain';g.setAttribute('aria-hidden','true');s.classList.add('has-grain');s.insertBefore(g,s.firstChild)});

    var forest=$('.forest'),layers=forest?$$('.pl',forest):[],speed=[.04,.09,.16];
    var queued=false,open=false;
    function frame(){
      queued=false;
      var sy=W.pageYOffset||H.scrollTop,max=H.scrollHeight-W.innerHeight,p=max>0?Math.min(1,Math.max(0,sy/max)):1,vh=W.innerHeight,vw=W.innerWidth;
      track.style.transform='translate3d('+((p-1)*100).toFixed(2)+'%,0,0)';
      var o=p>.985;if(o!==open){open=o;fl.classList.toggle('fl-open',o)}
      if(forest){
        var fr=forest.getBoundingClientRect();
        if(fr.bottom>0&&fr.top<vh){
          var t=(fr.top+fr.height/2-vh/2)/vh;
          layers.forEach(function(l,i){l.style.transform='translate3d('+(t*speed[i]*vw*-1).toFixed(1)+'px,0,0)'});
        }
      }
    }
    function req(){if(!queued){queued=true;W.requestAnimationFrame(frame)}}
    W.addEventListener('scroll',req,{passive:true});
    W.addEventListener('resize',req,{passive:true});
    req();
  })();

  /* 15% offer card: shows days left, hides itself after its end date (set in build.py) */
  var off=$('[data-end]');
  if(off){
    var end=Date.parse(off.getAttribute('data-end')+'T23:59:59');
    if(!isNaN(end)){
      if(Date.now()>end){off.hidden=true;if(off.parentNode)off.parentNode.classList.add('no-offer')}
      else{var n=Math.ceil((end-Date.now())/864e5),l=$('[data-left]',off);if(l)l.textContent=n+(n===1?' day left':' days left')}
    }
  }

  /* estimate request */
  var f=$('#est');
  if(!f)return;
  var EMAIL=f.getAttribute('data-email'),PHONE=f.getAttribute('data-phone');
  var steps=$$('fieldset[data-step]',f),cur=0;
  var bar=$('.prog i',f.parentNode),lab=$('#stepn'),back=$('#back'),next=$('#next'),send=$('#send'),done=$('#done');
  var ans={};

  function val(name){var c=$('input[name="'+name+'"]:checked',f);return c?c.value:''}
  function okStep(i){
    var s=steps[i],k=s.getAttribute('data-step');
    if(k==='need'||k==='material'||k==='length')return !!val(k);
    if(k==='where')return $('#city').value.trim().length>1;
    if(k==='contact'){return $('#name').value.trim().length>0&&($('#phone').value.trim().length>=7||/\S+@\S+\.\S+/.test($('#email').value))}
    return true;
  }
  function show(i,focus){
    cur=i;
    steps.forEach(function(s,n){s.hidden=n!==i});
    bar.style.width=((i+1)/steps.length*100)+'%';
    lab.textContent='Step '+(i+1)+' of '+steps.length;
    back.hidden=i===0;
    next.hidden=i===steps.length-1;
    send.hidden=i!==steps.length-1;
    refresh();
    if(focus){var l=$('legend',steps[i]);if(l){l.setAttribute('tabindex','-1');l.focus()}}
  }
  function refresh(){
    next.disabled=!okStep(cur);
    next.setAttribute('aria-disabled',next.disabled?'true':'false');
  }
  f.addEventListener('input',refresh);
  f.addEventListener('change',function(e){
    refresh();
    /* choosing a card moves on by itself, but never on the last steps */
    if(e.target&&e.target.type==='radio'&&cur<3&&okStep(cur))setTimeout(function(){if(okStep(cur))show(cur+1,true)},180);
  });
  next.addEventListener('click',function(){if(okStep(cur))show(cur+1,true)});
  back.addEventListener('click',function(){if(cur>0)show(cur-1,true)});

  function msg(){
    var lines=[
      'Free estimate request',
      '',
      'Work needed: '+val('need'),
      'Material: '+val('material'),
      'Rough length: '+val('length'),
      'City: '+$('#city').value.trim(),
      'Notes: '+($('#notes').value.trim()||'none'),
      '',
      'Name: '+$('#name').value.trim(),
      'Phone: '+($('#phone').value.trim()||'not given'),
      'Email: '+($('#email').value.trim()||'not given')
    ];
    return lines.join('\n');
  }
  f.addEventListener('submit',function(e){
    e.preventDefault();
    if(!okStep(cur)){
      var er=$('#contact-err');
      if(er)er.textContent='Please add your name and either a phone number or an email.';
      return;
    }
    var body=msg();
    $('#copy-text').value=body;
    var href='mailto:'+EMAIL+'?subject='+encodeURIComponent('Free estimate request from '+$('#name').value.trim())+'&body='+encodeURIComponent(body);
    $('#mail-link').setAttribute('href',href);
    f.hidden=true;$('.prog',f.parentNode).hidden=true;lab.hidden=true;
    done.hidden=false;
    var h=$('h2',done);h.setAttribute('tabindex','-1');h.focus();
    window.location.href=href;
  });
  var cp=$('#copy');
  if(cp)cp.addEventListener('click',function(){
    var t=$('#copy-text');t.select();
    var ok=false;try{ok=document.execCommand('copy')}catch(x){}
    if(navigator.clipboard&&!ok){navigator.clipboard.writeText(t.value);ok=true}
    cp.textContent=ok?'Copied':'Press copy on your keyboard';
  });
  show(0,false);
})();
