/* "Meet the dinosaur" pages: greeter video, size game, footprints trail and explorer badge. Nothing is stored or sent. */
(function(){
var $=function(s){return document.querySelector(s)},got={},stops=[].slice.call(document.querySelectorAll('.trail [data-stop]'));
/* video plays only while it is on screen, and never if the visitor asked for less motion */
var v=$('#meetv'),calm=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
if(v&&calm)v.controls=true;
else if(v&&'IntersectionObserver' in window)new IntersectionObserver(function(e){if(e[0].isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(x){if(x&&x.name==='NotAllowedError')v.controls=true})}else v.pause()},{threshold:.25}).observe(v);
function mark(n){if(got[n])return;got[n]=1;stops.forEach(function(a){if(a.getAttribute('data-stop')===n){a.classList.add('got');a.querySelector('i').textContent='\u2713'}});
 if(window.hjTrack)hjTrack('t-rex adventure: '+n);
 var c=Object.keys(got).length,m=$('#trailmsg');if(m)m.textContent=c<stops.length?c+' of '+stops.length+' footprints found':'All footprints found! Your badge is waiting below.';
 if(c===stops.length)badge()}
document.addEventListener('hj-done',function(e){mark(e.detail)});
var st=$('#storyend');if(st&&'IntersectionObserver' in window)new IntersectionObserver(function(e){if(e[0].isIntersecting)mark('story')},{threshold:1}).observe(st);
/* size game: how many of you make one T. rex */
var h=$('#kidh'),out=$('#kidout'),row=$('#kidrow');
function size(){var cm=+h.value,n=1200/cm,ft=Math.floor(cm/30.48),inch=Math.round((cm/2.54)-ft*12);if(inch===12){ft++;inch=0}
 $('#kidlab').textContent=cm+' cm ('+ft+' ft '+inch+' in)';out.innerHTML='You would need about <b>'+Math.round(n)+' of you</b>, lying head to toe, to be as long as one T. rex.';
 var w=100/n,s='';for(var i=0;i<Math.floor(n+.02);i++)s+='<i style="width:'+w.toFixed(2)+'%"></i>';row.innerHTML=s}
if(h){size();h.addEventListener('input',function(){size();mark('size')});h.addEventListener('change',function(){mark('size')})}
/* badge */
function badge(){var b=$('#badge');if(!b)return;b.classList.add('won');$('#badgehead').textContent='You did it, T. rex explorer!';$('#badgetext').textContent='You found every footprint. Save your badge, or print it and wear it.';
 var c=document.createElement('canvas');c.width=c.height=900;var x=c.getContext('2d');
 x.fillStyle='#fff';x.fillRect(0,0,900,900);x.beginPath();x.arc(450,450,425,0,7);x.fillStyle='#0B4250';x.fill();x.beginPath();x.arc(450,450,390,0,7);x.lineWidth=14;x.setLineDash([4,30]);x.lineCap='round';x.strokeStyle='#FFC53D';x.stroke();x.setLineDash([]);
 var im=$('#badgeimg');x.save();x.beginPath();x.arc(450,370,225,0,7);x.clip();if(im&&im.complete)x.drawImage(im,0,im.naturalHeight*.16,im.naturalWidth,im.naturalWidth,225,145,450,450);x.restore();
 x.textAlign='center';x.fillStyle='#FFC53D';x.font='800 74px Fraunces,Georgia,serif';x.fillText('T. rex Explorer',450,680);x.fillStyle='#fff';x.font='700 34px "Atkinson Hyperlegible",sans-serif';x.fillText('kipjuniper.com',450,738);
 var a=$('#badgesave');a.href=c.toDataURL('image/png');a.hidden=false}
})();
