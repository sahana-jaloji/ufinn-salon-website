(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
// mobile menu
const b=$('.burger'),m=$('.menu');
b&&b.addEventListener('click',()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
// reveal
if('IntersectionObserver' in window){const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.15});$$('.reveal').forEach(el=>io.observe(el))}else $$('.reveal').forEach(el=>el.classList.add('in'));
// testimonial card stack
const deck=$('.deck');
if(deck){
  const cards=$$('article',deck);let a=0,t;
  const render=()=>cards.forEach((c,i)=>{const p=(i-a+cards.length)%cards.length;
    c.style.zIndex=cards.length-p;
    c.style.transform=`translateY(${p*20}px) scale(${1-p*.05}) rotate(${p?(p%2?1.6:-1.6):0}deg)`;
    c.style.opacity=p>2?0:1;c.setAttribute('aria-hidden',p?'true':'false')});
  const go=d=>{a=(a+d+cards.length)%cards.length;render()};
  const auto=()=>{clearInterval(t);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)t=setInterval(()=>go(1),5500)};
  $('.next')?.addEventListener('click',()=>{go(1);auto()});$('.prev')?.addEventListener('click',()=>{go(-1);auto()});
  cards.forEach(c=>c.addEventListener('click',()=>{go(1);auto()}));
  deck.addEventListener('mouseenter',()=>clearInterval(t));deck.addEventListener('mouseleave',auto);
  let sx=0;deck.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
  deck.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40){go(d<0?1:-1);auto()}});
  render();auto();
}
// videos: click to play, one at a time
$$('.vcard').forEach(c=>{const v=$('video',c),btn=$('.play',c);
  btn.addEventListener('click',()=>{$$('.vcard video').forEach(o=>{if(o!==v)o.pause()});v.controls=true;v.play();c.classList.add('playing')});
  v.addEventListener('ended',()=>{c.classList.remove('playing');v.controls=false})});
// autoplay loop videos only when visible
const loops=$$('video[data-loop]');
if(loops.length&&'IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const vo=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting?x.target.play().catch(()=>{}):x.target.pause()));loops.forEach(v=>vo.observe(v))}
// gallery filter + lightbox
const chips=$$('.chip');
chips.forEach(c=>c.addEventListener('click',()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));
  $$('.masonry figure').forEach(f=>f.hidden=!(c.dataset.f==='all'||f.dataset.cat===c.dataset.f))}));
const lb=$('.lb');
if(lb){const im=$('img',lb);
  $$('.masonry figure').forEach(f=>f.addEventListener('click',()=>{const s=$('img',f);im.src=s.dataset.full||s.src;im.alt=s.alt;lb.showModal()}));
  lb.addEventListener('click',e=>{if(e.target!==im)lb.close()})}
// count-up numbers
const nums=$$('[data-count]');
if(nums.length){
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const run=el=>{const to=+el.dataset.count,dec=+(el.dataset.dec||0),box=el.closest('.stat');box&&box.classList.add('in');
    if(reduce){el.textContent=to.toFixed(dec);return}
    const t0=performance.now(),d=1800;
    const tick=t=>{const k=Math.min((t-t0)/d,1),e=1-Math.pow(1-k,3);el.textContent=(to*e).toFixed(dec);if(k<1)requestAnimationFrame(tick)};
    el.textContent=(0).toFixed(dec);requestAnimationFrame(tick)};
  if('IntersectionObserver' in window){const co=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){run(x.target);co.unobserve(x.target)}}),{threshold:.6});nums.forEach(n=>co.observe(n))}
  else nums.forEach(n=>{n.textContent=(+n.dataset.count).toFixed(+(n.dataset.dec||0));n.closest('.stat')?.classList.add('in')});
}
// contact form -> WhatsApp
const form=$('#book');
if(form)form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form);
  const msg=`Hi U Finn Unisex Salon! I'd like to book.\nName: ${d.get('name')}\nService: ${d.get('service')}\nPreferred day/time: ${d.get('when')||'flexible'}\n${d.get('note')||''}`;
  window.open('https://wa.me/919972313816?text='+encodeURIComponent(msg),'_blank','noopener')});
})();
