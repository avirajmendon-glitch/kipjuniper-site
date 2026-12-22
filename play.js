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
function showQ(){if(!qb)return;if(qi>=Q.length){qb.innerHTML='<p class="dotw-name">You scored '+score+' out of '+Q.length+'!</p><p>'+(score===Q.length?'Dino expert! 🦕':'Great try! Want to play again?')+'</p><button class="btn sun" id="qagain" type="button">Play again</button>';document.getElementById('qagain').onclick=function(){qi=0;score=0;showQ()};return}
var q=Q[qi];qb.innerHTML='<p style="color:#C8E6EA;margin:0">Question '+(qi+1)+' of '+Q.length+'</p><p style="font-size:1.15rem;font-weight:700">'+q[0]+'</p>'+q[1].map(function(o,i){return '<button class="qopt" type="button" data-i="'+i+'">'+o+'</button>'}).join('');
[].forEach.call(qb.querySelectorAll('.qopt'),function(b){b.onclick=function(){var i=+b.getAttribute('data-i');var ok=i===q[2];if(ok)score++;b.classList.add(ok?'right':'wrong');if(!ok)qb.querySelectorAll('.qopt')[q[2]].classList.add('right');[].forEach.call(qb.querySelectorAll('.qopt'),function(x){x.disabled=true});setTimeout(function(){qi++;showQ()},1100)}})}
showQ();
/* ---- colouring ---- */
var cv=document.getElementById('ccv');if(!cv)return;var cx=cv.getContext('2d');
var cols=['#E5484D','#FF8A3D','#FFC53D','#5CC27E','#2E9D5B','#5AB0F0','#3B5BDB','#8A5CF6','#F2638C','#8B5A2B','#A0A8B8','#FFFFFF'];
var cur=cols[3],hist=[],pal=document.getElementById('cpal');
pal.innerHTML=cols.map(function(c,i){return '<button type="button" style="background:'+c+'" aria-label="colour '+(i+1)+'" aria-pressed="'+(c===cur)+'" data-c="'+c+'"></button>'}).join('');
pal.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;cur=b.getAttribute('data-c');[].forEach.call(pal.children,function(x){x.setAttribute('aria-pressed',x===b)})});
var img=new Image();img.onload=function(){cx.fillStyle='#fff';cx.fillRect(0,0,cv.width,cv.height);cx.drawImage(img,0,0,cv.width,cv.height);hist=[cx.getImageData(0,0,cv.width,cv.height)]};img.src='/free/t-rex-line.png';
function hex(h){return [parseInt(h.substr(1,2),16),parseInt(h.substr(3,2),16),parseInt(h.substr(5,2),16)]}
function fill(x,y){var w=cv.width,h=cv.height,id=cx.getImageData(0,0,w,h),p=id.data,i0=(y*w+x)*4;
 var tr=p[i0],tg=p[i0+1],tb=p[i0+2];if(tr+tg+tb<200)return;var c=hex(cur);if(tr===c[0]&&tg===c[1]&&tb===c[2])return;
 var st=[[x,y]],seen=new Uint8Array(w*h);
 function same(i){return Math.abs(p[i]-tr)+Math.abs(p[i+1]-tg)+Math.abs(p[i+2]-tb)<60&&p[i]+p[i+1]+p[i+2]>200}
 while(st.length){var q=st.pop(),qx=q[0],qy=q[1];var lx=qx;while(lx>0&&!seen[qy*w+lx-1]&&same((qy*w+lx-1)*4))lx--;var rx=qx;while(rx<w-1&&!seen[qy*w+rx+1]&&same((qy*w+rx+1)*4))rx++;
  for(var k=lx;k<=rx;k++){var j=qy*w+k;seen[j]=1;p[j*4]=c[0];p[j*4+1]=c[1];p[j*4+2]=c[2];
   if(qy>0&&!seen[j-w]&&same((j-w)*4))st.push([k,qy-1]);if(qy<h-1&&!seen[j+w]&&same((j+w)*4))st.push([k,qy+1])}}
 cx.putImageData(id,0,0);hist.push(id);if(hist.length>20)hist.splice(1,1)}
cv.addEventListener('click',function(e){var r=cv.getBoundingClientRect();fill(Math.floor((e.clientX-r.left)*cv.width/r.width),Math.floor((e.clientY-r.top)*cv.height/r.height))});
document.getElementById('cundo').onclick=function(){if(hist.length>1){hist.pop();cx.putImageData(hist[hist.length-1],0,0)}};
document.getElementById('cclear').onclick=function(){if(hist.length){cx.putImageData(hist[0],0,0);hist=[hist[0]]}};
document.getElementById('csave').addEventListener('click',function(){this.href=cv.toDataURL('image/png')});
})();
