(()=>{const W=document.querySelector('#fl-ablauf .sc');if(!W)return;W.style.position='relative';
const draw=()=>{W.querySelectorAll('.sc-cn').forEach(e=>e.remove());if(innerWidth<=900)return;const wr=W.getBoundingClientRect();
const T=[...W.querySelectorAll('.sc-tx')];for(let i=0;i<T.length-1;i++){const p=T[i].querySelector('p').getBoundingClientRect(),n=T[i+1].querySelector('.sc-ic').getBoundingClientRect(),ic=T[i].querySelector('.sc-ic').getBoundingClientRect();
const top=p.bottom-wr.top+40,bot=n.top-wr.top-40;if(bot-top<60)continue;const c=document.createElement('div');c.className='sc-cn';c.style.cssText=`left:${ic.left-wr.left+ic.width/2}px;top:${top}px;height:${bot-top}px`;c.innerHTML=`<i></i><b>${i+2}</b><i></i>`;W.appendChild(c)}};
addEventListener('resize',draw);addEventListener('load',draw);setTimeout(draw,300);setTimeout(draw,1200);if(window.ResizeObserver)new ResizeObserver(draw).observe(W);})();
