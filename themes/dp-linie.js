(()=>{const W=document.querySelector('#fl-ablauf .steps');if(!W)return;W.style.position='relative';
const sv=document.createElementNS('http://www.w3.org/2000/svg','svg');sv.classList.add('cn');W.prepend(sv);
const seg=(a,b)=>{const my=(a.y+b.y)/2,dx=Math.sign(b.x-a.x)||1,r=Math.min(24,Math.abs(b.x-a.x)/2,(b.y-a.y)/4);return`M${a.x} ${a.y} V${my-r} Q${a.x} ${my} ${a.x+dx*r} ${my} H${b.x-dx*r} Q${b.x} ${my} ${b.x} ${my+r} V${b.y}`};
const draw=()=>{const wr=W.getBoundingClientRect();sv.setAttribute('width',wr.width);sv.setAttribute('height',wr.height);sv.setAttribute('viewBox',`0 0 ${wr.width} ${wr.height}`);
const M=[...W.querySelectorAll('.step .mock')].map(m=>{const r=m.getBoundingClientRect();return{cx:(r.left+r.right)/2-wr.left,t:r.top-wr.top,b:r.bottom-wr.top}});
let h='';for(let i=0;i<M.length-1;i++){const a={x:M[i].cx,y:M[i].b},b={x:M[i+1].cx,y:M[i+1].t};h+=`<path d="${seg(a,b)}"/><circle cx="${(a.x+b.x)/2}" cy="${(a.y+b.y)/2}" r="5"/>`}sv.innerHTML=h};
addEventListener('resize',draw);addEventListener('load',draw);setTimeout(draw,300);setTimeout(draw,1200);
if(window.ResizeObserver)new ResizeObserver(draw).observe(W);})();
