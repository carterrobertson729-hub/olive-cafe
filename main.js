(function(){
var b=document.querySelector('.burger'),n=document.querySelector('nav');
if(b)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
var el=document.getElementById('status');if(!el)return;
var cfg=JSON.parse(el.dataset.open);
var p=new Intl.DateTimeFormat('en-US',{timeZone:'America/Chicago',weekday:'short',hour:'numeric',hour12:false}).formatToParts(new Date());
var wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.find(x=>x.type==='weekday').value);
var h=parseInt(p.find(x=>x.type==='hour').value,10)%24;var r=cfg[wd];
if(r&&h>=r[0]&&h<r[1]){el.innerHTML='<b>Open now</b> until '+(r[1]>12?r[1]-12:r[1])+' pm'}
else{el.className+=' closed';el.innerHTML='<b>Closed now</b> See hours below'}
})();
