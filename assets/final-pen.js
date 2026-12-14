// Final edition only. Marker ink sits behind text; math spacing stays untouched.
document.addEventListener('DOMContentLoaded',()=>{
 const sheet=document.querySelector('#final-sheet');if(!sheet)return;
 const textBefore=sheet.textContent;let seed=1613;
 const rand=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);
 sheet.querySelectorAll('mark').forEach(mark=>{
  const top=7+rand()*13,bottom=83+rand()*10,tilt=rand()*12-6;
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 100" preserveAspectRatio="none"><path d="M4 ${top+5} Q75 ${top-6} 149 ${top+2} T297 ${top+tilt} L292 ${bottom-2} Q220 ${bottom+5} 149 ${bottom} T1 ${bottom+tilt} Z" fill="#efcb53" opacity=".29"/><path d="M7 ${top+10} Q145 ${top-1} 295 ${top+tilt+6} L289 ${bottom-8} Q143 ${bottom-1} 3 ${bottom-5} Z" fill="#efcb53" opacity=".13"/></svg>`;
  mark.style.backgroundImage=`url("data:image/svg+xml,${encodeURIComponent(svg)}")`;
  mark.style.backgroundSize='100% 100%';mark.style.backgroundRepeat='no-repeat';
 });
 // A shared writing direction within each paragraph avoids independently jittery letters.
 sheet.querySelectorAll('.column p').forEach(p=>{
  const slant=(rand()-.5)*1.4,phase=rand()*Math.PI*2;
  [...p.querySelectorAll('.pen-word')].filter(w=>!w.closest('.katex')).forEach((word,i)=>{
   word.style.display='inline-block';
   word.style.transform=`translateY(${(.015*Math.sin(phase+i*.55)).toFixed(3)}em) skewX(${(slant+(rand()-.5)*.45).toFixed(2)}deg)`;
   word.style.opacity=(.97+rand()*.03).toFixed(3);
  });
 });
 sheet.querySelectorAll('.pen-letter').forEach(glyph=>{
  if(!glyph.closest('.katex')&&/^[near]$/.test(glyph.textContent)&&rand()<.45)glyph.style.setProperty('--final-pen','PersonalFinalAlternate');
  const precise=glyph.classList.contains('pen-digit')||glyph.closest('.msupsub');
  const factor=precise?0:glyph.closest('.katex')?.35:.65;
  glyph.style.opacity='1';
  glyph.style.transform=glyph.style.transform
   .replace(/rotate\(([-\d.]+)deg\)/,(_,a)=>`rotate(${(Number(a)*factor).toFixed(3)}deg)`)
   .replace(/translateY\(([-\d.]+)em\)/,(_,a)=>`translateY(${(Number(a)*factor).toFixed(4)}em)`)
   .replace(/scaleX\([\d.]+\)/,'scaleX(1)');
 });
 // Occasional small indents and spacing differences, within the column gutters.
 sheet.querySelectorAll('.column p').forEach((p,index)=>{
  p.style.position='relative';p.style.left=`${(-rand()*.35).toFixed(2)}px`;
  const grouped=sheet.classList.contains('personal-content');
  p.style.marginTop=`${((grouped?.1:1.6)+rand()*(grouped?.2:.4)).toFixed(2)}px`;
  p.style.marginBottom=`${((grouped?.1:1.6)+rand()*(grouped?.2:.4)).toFixed(2)}px`;
  if(index%6===2&&!p.firstElementChild?.classList.contains('math-inline'))p.style.textIndent=grouped?'0.6px':'1.8px';
 });
 if(sheet.textContent!==textBefore)throw new Error('Pen styling changed content');
});
