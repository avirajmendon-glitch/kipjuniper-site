/* Cookie consent + Meta Pixel. Pixel loads only after "Allow". */
(function(){
  var PIXEL='1974929883884634', KEY='hj-consent';
  var box=document.getElementById('consent');
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  function track(){
    if(!PIXEL||window.fbq)return;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init',PIXEL);fbq('track','PageView');
    var bk=document.body.getAttribute('data-book');
    if(bk)fbq('track','ViewContent',{content_ids:[bk],content_type:'product'});
  }
  document.addEventListener('click',function(ev){
    var a=ev.target.closest&&ev.target.closest('[data-buy],#dl');
    if(a&&window.fbq){
      if(a.id==='dl')fbq('track','Lead',{content_name:'free t-rex page'});
      else fbq('track','InitiateCheckout',{content_ids:[document.body.getAttribute('data-book')],content_type:'product'});
    }
    var o=ev.target.closest&&ev.target.closest('[data-consent-open]');if(o&&box){box.classList.add('show')}
    var c=ev.target.closest&&ev.target.closest('[data-consent]');
    if(c){var v=c.getAttribute('data-consent');set(v);box.classList.remove('show');if(v==='yes')track();else if(window.fbq){location.reload()}}
  });
  var v=get();
  if(v==='yes')track();
  else if(!v&&PIXEL&&box)box.classList.add('show');
})();
