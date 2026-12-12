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

  /* hero video: hold still (poster only) for reduced motion or data saver */
  (function(){
    var v=$('.hv');if(!v)return;
    var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(rm){v.pause();v.removeAttribute('autoplay');while(v.firstChild)v.removeChild(v.firstChild);v.load()}
  })();

  /* hero: sun and rays lean with the mouse or the tilt of the phone */
  (function(){
    var sf=$('.sunfx');if(!sf)return;
    if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    var q=false,x=0,y=0;
    function go(){q=false;sf.style.transform='translate3d('+(x*-26).toFixed(1)+'px,'+(y*-18).toFixed(1)+'px,0)'}
    function req(){if(!q){q=true;requestAnimationFrame(go)}}
    window.addEventListener('pointermove',function(e){if(e.pointerType&&e.pointerType!=='mouse')return;x=e.clientX/innerWidth*2-1;y=e.clientY/innerHeight*2-1;req()},{passive:true});
    if(window.DeviceOrientationEvent&&typeof DeviceOrientationEvent.requestPermission!=='function'){
      window.addEventListener('deviceorientation',function(e){if(e.gamma==null)return;x=Math.max(-1,Math.min(1,e.gamma/25));y=Math.max(-1,Math.min(1,(e.beta-45)/25));req()},{passive:true});
    }
  })();

  /* background life: pine parallax, light rays + sawdust, reactive wood grain, scroll fence line.
     Skipped for people who ask for less motion; lite mode for slow phones. Transforms only, one rAF per scroll/move. */
  (function(){
    if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    var lite=false;
    var body=document.body,W=window,H=document.documentElement;
    var rnd=function(a,b){return a+Math.random()*(b-a)};
    body.classList.add('fx-on');

    /* light rays + sawdust */
    var fx=document.createElement('div');fx.className='fx'+(lite?' lite':'');fx.setAttribute('aria-hidden','true');
    var h='';
    [].forEach(function(r,i){
      h+='<i class="ray" style="--x:'+r[0]+'%;--w:'+r[1]+'px;--d:'+r[2]+'s;--dl:-'+(i*3)+'s"></i>';
    });
    var n=30;
    for(var i=0;i<n;i++){
      h+='<i class="sd" style="--x:'+rnd(2,98).toFixed(1)+'%;--s:'+rnd(2,4.2).toFixed(1)+'px;--sw:'+rnd(-70,70).toFixed(0)+'px;--d:'+rnd(15,28).toFixed(1)+'s;--dl:-'+rnd(0,26).toFixed(1)+'s"></i>';
    }
    fx.innerHTML=h;body.appendChild(fx);

    /* fence line along the bottom */
    var fl=document.createElement('div');fl.className='fenceline';fl.setAttribute('aria-hidden','true');
    fl.innerHTML='<div class="fl-track"><b class="gate"><i></i><i></i></b></div>';
    body.appendChild(fl);var track=fl.firstChild;

    /* wood grain layers */
    var secs=$$('.sec.dark,.deals'),grains=[];
    secs.forEach(function(s){var g=document.createElement('i');g.className='grain';g.setAttribute('aria-hidden','true');s.classList.add('has-grain');s.insertBefore(g,s.firstChild);grains.push([s,g])});

    var forest=$('.forest'),layers=forest?$$('.pl',forest):[],speed=[.04,.09,.16];
    var mx=0,my=0,queued=false;
    function frame(){
      queued=false;
      var sy=W.pageYOffset||H.scrollTop,max=H.scrollHeight-W.innerHeight,p=max>0?Math.min(1,Math.max(0,sy/max)):1,vh=W.innerHeight,vw=W.innerWidth;
      var reads=grains.map(function(x){var r=x[0].getBoundingClientRect();return r.bottom>-60&&r.top<vh+60?(r.top+r.height/2-vh/2):null});
      var fr=forest?forest.getBoundingClientRect():null;
      track.style.transform='translate3d('+((p-1)*100).toFixed(2)+'%,0,0)';
      fl.classList.toggle('fl-open',p>.985);
      grains.forEach(function(x,i){
        if(reads[i]===null)return;
        x[1].style.transform='translate3d('+(-mx*16).toFixed(1)+'px,'+(reads[i]*-.06-my*12).toFixed(1)+'px,0)';
      });
      if(fr&&fr.bottom>0&&fr.top<vh){
        var t=(fr.top+fr.height/2-vh/2)/vh;
        layers.forEach(function(l,i){l.style.transform='translate3d('+(t*speed[i]*vw*-1).toFixed(1)+'px,'+(t*(i*6)).toFixed(1)+'px,0)'});
      }
    }
    function req(){if(!queued){queued=true;W.requestAnimationFrame(frame)}}
    W.addEventListener('scroll',req,{passive:true});
    W.addEventListener('resize',req,{passive:true});
    if(!lite){
      W.addEventListener('pointermove',function(e){if(e.pointerType&&e.pointerType!=='mouse')return;mx=e.clientX/W.innerWidth*2-1;my=e.clientY/W.innerHeight*2-1;req()},{passive:true});
      if(W.DeviceOrientationEvent&&typeof W.DeviceOrientationEvent.requestPermission!=='function'){
        W.addEventListener('deviceorientation',function(e){
          if(e.gamma==null||e.beta==null)return;
          mx=Math.max(-1,Math.min(1,e.gamma/30));my=Math.max(-1,Math.min(1,(e.beta-45)/30));req();
        },{passive:true});
      }
    }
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
