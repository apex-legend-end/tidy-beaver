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
