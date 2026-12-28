/* Counts button taps with GoatCounter (cookie-free). Shows in the visitor panel as events. */
(function(){
  function send(name){try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:name,title:name,event:true})}catch(e){}}
  window.hjTrack=send;
  var page=document.body.getAttribute('data-book')||location.pathname.replace(/\//g,' ').trim()||'home';
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.href||'';var f=a.closest('[data-from]'),at=f?f.getAttribute('data-from'):page;
    if(/amazon\.ca/.test(h))send('amazon-ca: '+at);
    else if(/amazon\.com/.test(h))send('amazon-com: '+at);
    else if(/etsy\.com/.test(h))send('etsy: '+page);
    else if(/docs\.google\.com\/forms/.test(h))send(/1FAIpQLSdBX0/.test(h)?'signup-form':'wish-box');
    else if(/\.pdf$/.test(h))send('download: '+h.split('/').pop());
    else if(/instagram|facebook/.test(h))send('social: '+(/instagram/.test(h)?'instagram':'facebook'));
  },true);
})();
