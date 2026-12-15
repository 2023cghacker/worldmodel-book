const dialog=document.querySelector('dialog'),one=id=>document.getElementById(id),all=s=>Array.from(document.querySelectorAll(s));
function move(id){
 const target=one(id)||one('ch1'),chapter=target.closest('article')||one('ch1');
 all('article').forEach(v=>{v.hidden=v!==chapter});
 all('video').forEach(v=>v.pause());
 one('chapter-sources').href='#refs'+chapter.id.slice(2);
 all('nav a').forEach(a=>{a.removeAttribute('aria-current');if(a.hash==='#'+target.id)a.setAttribute('aria-current','location')});
 document.title=chapter.querySelector('h1').textContent+' · 世界模型原理与方法';
 if(chapter===target)window.scrollTo(0,0);else target.scrollIntoView();
}
one('toc').onclick=()=>{
 const id=document.querySelector('article:not([hidden])').id;
 all('nav details').forEach(d=>d.open=d.dataset.chapter===id);
 dialog.showModal();let a=document.querySelector('nav a[href="#'+id+'"]');if(a)dialog.scrollTop=Math.max(0,a.offsetTop-108)
};
one('close').onclick=()=>dialog.close();
dialog.addEventListener('click',e=>{if(e.target===dialog&&e.clientX>dialog.getBoundingClientRect().right)dialog.close()});
document.addEventListener('click',e=>{
 const a=e.target.closest('a[href^="#"]');if(!a)return;
 e.preventDefault();if(dialog.open)dialog.close();if(location.hash!==a.hash)history.pushState(null,'',a.hash);move(a.hash.slice(1))
});
if('scrollRestoration'in history)history.scrollRestoration='manual';
window.addEventListener('popstate',()=>move(location.hash.slice(1)));
window.addEventListener('hashchange',()=>move(location.hash.slice(1)));
document.addEventListener('keydown', event => {
 if(dialog.open || event.altKey || event.metaKey || event.ctrlKey || event.shiftKey ||
    event.target.closest('input,select,video,textarea,[contenteditable]')) return;
 if(event.key!=='ArrowLeft' && event.key!=='ArrowRight') return;
 const side=event.key==='ArrowRight'?'last':'first';
 document.querySelector('article:not([hidden]) footer > a:'+side+'-child')?.click();
});
one('font').onclick=()=>{const s=document.documentElement.style;s.setProperty('--sz',s.getPropertyValue('--sz')==='21px'?'':s.getPropertyValue('--sz')?'21px':'20px')};
all('[data-lab]').forEach(connectLab);
move(location.hash.slice(1)||'ch1');
all('.network').forEach(section=>{
 const buttons=Array.from(section.querySelectorAll('.guide button'));
 buttons.forEach(btn=>btn.addEventListener('click',()=>{
  const units=btn.getAttribute('aria-pressed')==='true'?'':btn.parentElement.dataset.units;
  buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===btn&&!!units)));
  section.querySelectorAll('[data-unit],[data-wire]').forEach(node=>{
   const keys=node.dataset.unit||node.dataset.wire;
   node.classList.toggle('dim',!!units&&[...keys].some(k=>!units.includes(k)));
  });
  if(section.getBoundingClientRect().top<65)section.scrollIntoView();
 }));
});
