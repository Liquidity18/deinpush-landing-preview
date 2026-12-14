(()=>{const W=document.querySelector('#fl-ablauf .sc');if(!W)return;W.style.position='relative';
// Positionen ohne Transform (Reveal-Animation) messen
const off=(el)=>{let t=0,l=0,e=el;while(e&&e!==W){t+=e.offsetTop;l+=e.offsetLeft;e=e.offsetParent}return{t,l,h:el.offsetHeight,w:el.offsetWidth}};
const draw=()=>{W.querySelectorAll('.sc-cn').forEach(e=>e.remove());if(innerWidth<=900)return;
const T=[...W.querySelectorAll('.sc-tx')],MK=[...W.querySelectorAll('.sc-row>.mock')];
for(let i=0;i<T.length-1;i++){const p=off(T[i].querySelector('p')),n=off(T[i+1].querySelector('.sc-ic')),ic=off(T[i].querySelector('.sc-ic'));
const a=p.t+p.h,z=n.t,mid=(a+z)/2,h=z-a-56;if(h<50)continue;const top=mid-h/2;
const m1=off(MK[i]),m2=off(MK[i+1]),cy=(m1.t+m1.h+m2.t)/2;
const c=document.createElement('div');c.className='sc-cn';c.style.cssText=`left:${ic.l+ic.w/2}px;top:${top}px;height:${h}px`;
c.innerHTML=`<i style="flex:none;height:${Math.max(0,cy-top-16)}px"></i><b><svg viewBox="0 0 14 8"><path d="M1 1l6 6 6-6"/></svg></b><i></i>`;W.appendChild(c)}};
addEventListener('resize',draw);addEventListener('load',draw);setTimeout(draw,300);setTimeout(draw,1200);setTimeout(draw,2500);document.fonts&&document.fonts.ready.then(draw);
if(window.ResizeObserver)new ResizeObserver(draw).observe(W);})();
