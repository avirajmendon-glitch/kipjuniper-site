(function(){
  var bs=document.querySelectorAll('.agefilter button'),cards=document.querySelectorAll('.pcard');
  [].forEach.call(bs,function(b){b.addEventListener('click',function(){
    var f=b.getAttribute('data-f');[].forEach.call(bs,function(x){x.setAttribute('aria-pressed',x===b)});
    [].forEach.call(cards,function(c){c.hidden=!(f==='all'||c.getAttribute('data-age')===f||(f==='4-6'&&c.getAttribute('data-age')==='3-9')||(f==='6-9'&&c.getAttribute('data-age')==='3-9'))});
  })});
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-dl]');if(a){if(window.fbq)fbq('track','Lead',{content_name:a.getAttribute('data-dl')});if(window.hjTrack)hjTrack('download-'+a.getAttribute('data-dl'))}});
})();
