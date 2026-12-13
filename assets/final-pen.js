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
 // Small word-level variations preserve character shapes, line height and numerals.
 sheet.querySelectorAll('p .pen-word').forEach(word=>{
  if(word.closest('.katex')||/[0-9]/.test(word.textContent))return;
  word.style.display='inline-block';
  word.style.transform=`translateY(${((rand()-.5)*.0455).toFixed(3)}em) skewX(${((rand()-.5)*1.43).toFixed(2)}deg)`;
 });
 sheet.querySelectorAll('.pen-letter').forEach(glyph=>{
  if(glyph.classList.contains('pen-digit')||glyph.closest('.msupsub'))return;
  glyph.style.transform=glyph.style.transform.replace(/rotate\(([-\d.]+)deg\)/,(_,a)=>`rotate(${(Number(a)*1.3).toFixed(3)}deg)`);
 });
 // Occasional small indents and spacing differences, within the column gutters.
 sheet.querySelectorAll('.column p').forEach((p,index)=>{
  p.style.position='relative';p.style.left=`${(-rand()*.35).toFixed(2)}px`;
  p.style.marginTop=`${(1.6+rand()*.4).toFixed(2)}px`;
  p.style.marginBottom=`${(1.6+rand()*.4).toFixed(2)}px`;
  if(index%6===2&&!p.firstElementChild?.classList.contains('math-inline'))p.style.textIndent='1.8px';
 });
 if(sheet.textContent!==textBefore)throw new Error('Pen styling changed content');
});
