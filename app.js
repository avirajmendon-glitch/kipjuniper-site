(function(){
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
/* watch */
var V=[['r1','Bold & Easy Dinosaurs','bold-and-easy-dinosaur-coloring-book'],['r2','Bugs & Insects','bugs-and-insects-coloring-book'],['r3','Sharks & Ocean Animals','sharks-and-ocean-animals-coloring-book'],['r4','Cozy Easter Bunnies','cozy-easter-bunnies-coloring-book']];
var V2=[['dq/b1-trex','The T-Rex Tracking Trail','t-rex-tracking-trail'],['dq/b2-turtle','Mystery of the Giant Sea Monsters','mystery-of-the-giant-sea-monsters'],['dq/b3-pterosaur','Flight of the Sky Giants','flight-of-the-sky-giants'],['dq/b4-stegosaurus','The Stegosaurus Secret (coming soon)','the-stegosaurus-secret'],['dq/b5-mammoth','Escape from Ice Age Island (coming soon)','escape-from-ice-age-island']];
var allVids=[];
function build(ph,V){
 ph.innerHTML=V.map(function(x){return '<div><div class="phone" role="button" tabindex="0" aria-label="Play the '+esc(x[1])+' video"><video src="/v/'+x[0]+'.mp4" poster="/v/'+x[0]+'.jpg" playsinline preload="none"></video><span class="lbl">'+esc(x[1])+'</span></div><a class="go" href="/books/'+x[2]+'/">See this book</a></div>'}).join('');
 [].forEach.call(ph.querySelectorAll('.phone'),function(p){var v=p.querySelector('video');allVids.push(v);
  var t=function(){if(v.paused){allVids.forEach(function(o){if(o!==v){o.pause();o.parentElement.classList.remove('on')}});v.muted=false;v.play();p.classList.add('on')}else{v.pause();p.classList.remove('on')}};
  p.addEventListener('click',t);p.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}});
  v.addEventListener('ended',function(){p.classList.remove('on')});});
}
var ph=document.getElementById('phones');if(ph)build(ph,V);
var ph2=document.getElementById('phones2');if(ph2)build(ph2,V2);
/* hero video */
var hv=document.getElementById('hv'),pz=document.getElementById('pz');
if(hv&&pz){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){hv.removeAttribute('autoplay');hv.pause();pz.textContent='Play video'}
 pz.onclick=function(){if(hv.paused){hv.play();pz.textContent='Pause video'}else{hv.pause();pz.textContent='Play video'}};
}
/* below-the-fold background video: load and play only while it's on screen */
var bg=document.querySelector('.bgv');
if(bg&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&!(navigator.connection&&navigator.connection.saveData)&&'IntersectionObserver' in window)
 new IntersectionObserver(function(x){if(x[0].isIntersecting){var q=bg.play();q&&q.catch&&q.catch(function(){})}else bg.pause()},{rootMargin:'200px'}).observe(bg);
/* share */
var url='https://kipjuniper.com';
var msg='Dino chapter books, colouring and activity books for kids 2 to 9, plus a free colouring page: ';
var wa=document.getElementById('wa');if(wa)wa.href='https://wa.me/?text='+encodeURIComponent(msg+url);
var cp=document.getElementById('copy');
if(cp)cp.onclick=function(){var ok=document.getElementById('ok');if(navigator.clipboard){navigator.clipboard.writeText(url).then(function(){ok.textContent='Link copied. Paste it into any chat.'},function(){ok.textContent='Copy this: '+url})}else ok.textContent='Copy this: '+url};
})();
