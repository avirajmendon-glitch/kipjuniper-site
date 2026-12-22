/* Highlight the visitor's likely Amazon store (Canada or USA). Nothing is stored or sent. */
(function(){
  var l=(navigator.languages&&navigator.languages.join(','))||navigator.language||'';
  var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
  var ca=/-CA\b/i.test(l)||/^America\/(Toronto|Vancouver|Edmonton|Winnipeg|Regina|Halifax|St_Johns|Moncton|Montreal|Whitehorse|Yellowknife|Iqaluit|Glace_Bay|Goose_Bay|Swift_Current|Dawson_Creek|Creston|Fort_Nelson|Rankin_Inlet|Resolute|Cambridge_Bay|Inuvik|Atikokan|Blanc-Sablon|Nipigon|Thunder_Bay|Rainy_River|Pangnirtung)/.test(tz);
  var us=!ca&&(/-US\b/i.test(l)||/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Boise|Indiana|Kentucky|North_Dakota|Juneau|Sitka|Nome|Adak|Menominee|Metlakatla|Yakutat)|^Pacific\/Honolulu/.test(tz));
  var pick=ca?'ca':(us?'us':null);if(!pick)return;
  var el=document.querySelector('.store[data-store="'+pick+'"]');if(!el)return;
  el.classList.add('mine');el.parentNode.insertBefore(el,el.parentNode.firstChild);
})();
