/* Home page effects: intro, scroll reveal, winter snow and frost, and a peeking dino whose eyes follow you. */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero=document.querySelector('.hero');if(!hero)return;
  /* rotate the opening scene every 3 days: forest, reef, bears, ice age */
  var SC=['forest','reef','bears','iceage'],day=Math.floor(Date.now()/86400000),sc=SC[Math.floor(day/3)%SC.length];
  if(sc!=='forest'){var hv=document.getElementById('hv'),po=hero.querySelector('.poster');
    if(po)po.src='/v/'+sc+'.jpg';
    if(hv){hv.poster='/v/'+sc+'.jpg';var so=hv.querySelector('source');if(so){so.src='/v/'+sc+'.mp4';hv.load();hv.play&&hv.play().catch(function(){})}}}
  hero.setAttribute('data-scene',sc);
  /* intro plays once per visit */
  var seen=false;try{seen=sessionStorage.getItem('hj-intro')==='1';sessionStorage.setItem('hj-intro','1')}catch(e){}
  if(seen||reduce)document.body.classList.add('seen');
  /* scroll reveal */
  var els=document.querySelectorAll('.series,.why li,.pbox');
  if('IntersectionObserver' in window&&!reduce){document.documentElement.classList.add('rv');
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.15});
    [].forEach.call(els,function(el){io.observe(el)})}
  /* winter (Dec, Jan, Feb) */
  var m=new Date().getMonth();
  if(m===11||m===0||m===1){document.body.classList.add('winter');
    var fr=document.createElement('div');fr.className='frost';fr.setAttribute('aria-hidden','true');hero.appendChild(fr);
    if(!reduce){var c=document.createElement('canvas');c.className='snow';c.setAttribute('aria-hidden','true');hero.appendChild(c);
      var x=c.getContext('2d'),W,H,F=[];function rs(){W=c.width=hero.clientWidth;H=c.height=hero.clientHeight}rs();addEventListener('resize',rs);
      var n=Math.min(70,Math.round(W/18));for(var i=0;i<n;i++)F.push({x:Math.random()*W,y:Math.random()*H,r:1+Math.random()*2.6,s:.3+Math.random()*.9,w:Math.random()*6});
      var run=true;new IntersectionObserver(function(e){run=e[0].isIntersecting;if(run)tick()}).observe(hero);
      function tick(){if(!run)return;x.clearRect(0,0,W,H);x.fillStyle='rgba(255,255,255,.85)';
        F.forEach(function(f){f.y+=f.s;f.w+=.01;f.x+=Math.sin(f.w)*.4;if(f.y>H){f.y=-5;f.x=Math.random()*W}x.beginPath();x.arc(f.x,f.y,f.r,0,6.283);x.fill()});requestAnimationFrame(tick)}
      tick()}}
  /* peeking dino with eyes that follow the mouse or finger */
  var pk=document.createElement('div');pk.className='peek';pk.setAttribute('aria-hidden','true');
  pk.innerHTML='<svg viewBox="0 0 200 150"><path d="M20 150 Q10 60 100 40 Q190 60 180 150Z" fill="#5CC27E" stroke="#08303A" stroke-width="5"/><path d="M70 44 L82 14 L96 40 Z M100 38 L116 8 L128 42 Z" fill="#FF8A3D" stroke="#08303A" stroke-width="4" stroke-linejoin="round"/>'+
    '<g><circle cx="72" cy="88" r="22" fill="#fff" stroke="#08303A" stroke-width="4"/><circle class="pp" cx="72" cy="88" r="10" fill="#08303A"/></g>'+
    '<g><circle cx="128" cy="88" r="22" fill="#fff" stroke="#08303A" stroke-width="4"/><circle class="pp" cx="128" cy="88" r="10" fill="#08303A"/></g>'+
    '<path d="M80 124 Q100 138 120 124" fill="none" stroke="#08303A" stroke-width="5" stroke-linecap="round"/></svg>';
  hero.appendChild(pk);
  var pp=pk.querySelectorAll('.pp'),cs=[[72,88],[128,88]];
  function look(px,py){var r=pk.getBoundingClientRect();if(!r.width)return;
    [].forEach.call(pp,function(p,i){var ex=r.left+cs[i][0]*r.width/200,ey=r.top+cs[i][1]*r.height/150,dx=px-ex,dy=py-ey,dd=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(9,dd/14);
      p.setAttribute('cx',cs[i][0]+dx/dd*k);p.setAttribute('cy',cs[i][1]+dy/dd*k)})}
  if(!reduce){addEventListener('pointermove',function(e){look(e.clientX,e.clientY)},{passive:true});
    addEventListener('pointerdown',function(e){look(e.clientX,e.clientY)},{passive:true});
    var t=0;setInterval(function(){if(matchMedia('(hover: none)').matches){t+=1;var r=pk.getBoundingClientRect();look(r.left+r.width/2+Math.cos(t)*200,r.top-80+Math.sin(t*1.3)*60)}},1600)}
})();
