(function(){
/* ---- dino of the week ---- */
var D=[
['Triceratops','About 9 m long','Its frill and three horns may have helped it show off and stay safe. It ate tough plants with a beak like a parrot.'],
['Stegosaurus','About 9 m long','The spikes on its tail are called a thagomizer. Its brain was about the size of a lemon!'],
['Tyrannosaurus rex','About 12 m long','T. rex had one of the strongest bites of any land animal ever, and teeth as long as a banana.'],
['Brachiosaurus','About 22 m long','Its front legs were longer than its back legs, so it stood like a giraffe and reached the tallest trees.'],
['Velociraptor','About 2 m long','The real Velociraptor was the size of a turkey and had feathers!'],
['Ankylosaurus','About 7 m long','It was covered in bony armour plates and had a heavy club on the end of its tail.'],
['Parasaurolophus','About 9 m long','The long crest on its head may have worked like a trumpet to make loud calls.'],
['Spinosaurus','About 14 m long','It had a huge sail on its back and loved to hunt fish in rivers.'],
['Pteranodon','Wings about 6 m wide','Not a dinosaur! It was a flying reptile that soared over the sea looking for fish.'],
['Mosasaurus','About 15 m long','A giant sea reptile with flippers and a strong tail. It lived in the oceans at the time of T. rex.'],
['Pachycephalosaurus','About 4.5 m long','It had a thick, dome-shaped skull up to 25 cm thick.'],
['Diplodocus','About 26 m long','Its tail was so long it may have cracked it like a whip.'],
['Iguanodon','About 10 m long','It had a sharp thumb spike, maybe for defence or for grabbing food.'],
['Woolly mammoth','About 3 m tall','Not a dinosaur: it lived in the Ice Age, only about 10,000 years ago, and had long shaggy fur.']];
var wk=Math.floor((Date.now()/86400000+3)/7);var d=D[wk%D.length];
var db=document.getElementById('dotw-body');
if(db)db.innerHTML='<p class="dotw-name">'+d[0]+'</p><p style="color:#C8E6EA;margin:4px 0 10px"><b>Size:</b> '+d[1]+'</p><p>'+d[2]+'</p><p style="color:#C8E6EA;font-size:.92rem">A new dinosaur every Sunday. Come back next week!</p>';
/* ---- quiz ---- */
var Q=[['Which dinosaur had three horns?',['Triceratops','Stegosaurus','Diplodocus'],0],['What do we call bones turned to stone?',['Fossils','Crystals','Shells'],0],['Which animals alive today are related to dinosaurs?',['Birds','Cats','Frogs'],0],['Was Pteranodon a dinosaur?',['Yes','No, a flying reptile'],1],['What did Brachiosaurus eat?',['Plants','Fish','Rocks'],0],['How did baby dinosaurs start life?',['From eggs','From seeds','From clouds'],0]];
var qi=0,score=0,qb=document.getElementById('qz-body');
function done(n){document.dispatchEvent(new CustomEvent('hj-done',{detail:n}))}
/* T. rex page has its own questions */
if(qb&&qb.getAttribute('data-set')==='trex')Q=[['What does "Tyrannosaurus rex" mean?',['Tyrant lizard king','Tiny dancing bird','Green grass eater'],0],['Which animals alive today are the closest family of T. rex?',['Crocodiles','Birds','Lizards'],1],['What did T. rex eat?',['Leaves','Only fish','Meat'],2],['Did T. rex ever meet a Stegosaurus?',['Yes, they were neighbours','No, they lived millions of years apart'],1],['About how long was a big T. rex?',['A bicycle','A school bus','A football field'],1]];
function showQ(){if(!qb)return;if(qi>=Q.length){done('quiz');qb.innerHTML='<p class="dotw-name">You scored '+score+' out of '+Q.length+'!</p><p>'+(score===Q.length?'Dino expert! 🦕':'Great try! Want to play again?')+'</p><button class="btn sun" id="qagain" type="button">Play again</button>';document.getElementById('qagain').onclick=function(){qi=0;score=0;showQ()};return}
var q=Q[qi];qb.innerHTML='<p style="color:#C8E6EA;margin:0">Question '+(qi+1)+' of '+Q.length+'</p><p style="font-size:1.15rem;font-weight:700">'+q[0]+'</p>'+q[1].map(function(o,i){return '<button class="qopt" type="button" data-i="'+i+'">'+o+'</button>'}).join('');
[].forEach.call(qb.querySelectorAll('.qopt'),function(b){b.onclick=function(){var i=+b.getAttribute('data-i');var ok=i===q[2];if(ok)score++;b.classList.add(ok?'right':'wrong');if(!ok)qb.querySelectorAll('.qopt')[q[2]].classList.add('right');[].forEach.call(qb.querySelectorAll('.qopt'),function(x){x.disabled=true});setTimeout(function(){qi++;showQ()},1100)}})}
showQ();
/* ---- colouring ---- */
var cv=document.getElementById('ccv');if(!cv)return;var cx=cv.getContext('2d');
var cols=['#E5484D','#FF8A3D','#FFC53D','#5CC27E','#2E9D5B','#5AB0F0','#3B5BDB','#8A5CF6','#F2638C','#8B5A2B','#A0A8B8','#FFFFFF'];
var cur=cols[3],hist=[],pal=document.getElementById('cpal');
pal.innerHTML=cols.map(function(c,i){return '<button type="button" style="background:'+c+'" aria-label="colour '+(i+1)+'" aria-pressed="'+(c===cur)+'" data-c="'+c+'"></button>'}).join('');
pal.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;cur=b.getAttribute('data-c');[].forEach.call(pal.children,function(x){x.setAttribute('aria-pressed',x===b)})});
var W=cv.width,H=cv.height,paint=document.createElement('canvas');paint.width=W;paint.height=H;var px=paint.getContext('2d');
px.fillStyle='#fff';px.fillRect(0,0,W,H);
var lines=new Image(),maskImg=new Image(),mask=null,ready=0;
function render(){cx.clearRect(0,0,W,H);cx.drawImage(paint,0,0);if(lines.complete)cx.drawImage(lines,0,0,W,H)}
function loaded(){if(++ready<2)return;var m=document.createElement('canvas');m.width=W;m.height=H;var mx=m.getContext('2d');mx.drawImage(maskImg,0,0,W,H);
 var d=mx.getImageData(0,0,W,H).data;mask=new Uint8Array(W*H);for(var i=0;i<W*H;i++)mask[i]=d[i*4]>128?1:0;hist=[px.getImageData(0,0,W,H)];render()}
lines.onload=loaded;maskImg.onload=loaded;lines.src='/free/t-rex-lines.png';maskImg.src='/free/t-rex-mask.png';
function hex(h){return [parseInt(h.substr(1,2),16),parseInt(h.substr(3,2),16),parseInt(h.substr(5,2),16)]}
function fill(x,y){if(!mask)return;var s=y*W+x;if(!mask[s]){/* tapped a line: look nearby for an area */var f=-1;for(var r=1;r<8&&f<0;r++)for(var dy=-r;dy<=r&&f<0;dy++)for(var dx=-r;dx<=r;dx++){var xx=x+dx,yy=y+dy;if(xx>=0&&yy>=0&&xx<W&&yy<H&&mask[yy*W+xx]){f=yy*W+xx;break}}if(f<0)return;s=f}
 var reg=new Uint8Array(W*H),st=[s],x0=W,x1=0,y0=H,y1=0;reg[s]=1;
 while(st.length){var q=st.pop(),qx=q%W,qy=(q-qx)/W;if(qx<x0)x0=qx;if(qx>x1)x1=qx;if(qy<y0)y0=qy;if(qy>y1)y1=qy;
  if(qx>0&&mask[q-1]&&!reg[q-1]){reg[q-1]=1;st.push(q-1)}if(qx<W-1&&mask[q+1]&&!reg[q+1]){reg[q+1]=1;st.push(q+1)}
  if(qy>0&&mask[q-W]&&!reg[q-W]){reg[q-W]=1;st.push(q-W)}if(qy<H-1&&mask[q+W]&&!reg[q+W]){reg[q+W]=1;st.push(q+W)}}
 /* grow the area under the thin lines so no white gaps show */
 var G=5;x0=Math.max(0,x0-G);x1=Math.min(W-1,x1+G);y0=Math.max(0,y0-G);y1=Math.min(H-1,y1+G);
 for(var g=0;g<G;g++){var add=[];for(var yy=y0;yy<=y1;yy++)for(var xx=x0;xx<=x1;xx++){var k=yy*W+xx;if(reg[k]||mask[k])continue;
   if((xx>0&&reg[k-1]===1)||(xx<W-1&&reg[k+1]===1)||(yy>0&&reg[k-W]===1)||(yy<H-1&&reg[k+W]===1))add.push(k)}for(var a=0;a<add.length;a++)reg[add[a]]=1}
 var id=px.getImageData(0,0,W,H),p=id.data,c=hex(cur);
 for(var yy=y0;yy<=y1;yy++)for(var xx=x0;xx<=x1;xx++){var k=yy*W+xx;if(reg[k]){p[k*4]=c[0];p[k*4+1]=c[1];p[k*4+2]=c[2]}}
 px.putImageData(id,0,0);done('color');hist.push(id);if(hist.length>20)hist.splice(1,1);render()}
cv.addEventListener('click',function(e){var r=cv.getBoundingClientRect();fill(Math.floor((e.clientX-r.left)*cv.width/r.width),Math.floor((e.clientY-r.top)*cv.height/r.height))});
document.getElementById('cundo').onclick=function(){if(hist.length>1){hist.pop();px.putImageData(hist[hist.length-1],0,0);render()}};
document.getElementById('cclear').onclick=function(){if(hist.length){px.putImageData(hist[0],0,0);hist=[hist[0]];render()}};
document.getElementById('csave').addEventListener('click',function(){this.href=cv.toDataURL('image/png')});
})();
