// Seeded pen variation is repeatable between the preview and its printed PDF.
document.addEventListener('DOMContentLoaded',()=>{
 let seed=9578;
 const random=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296;};
 document.querySelectorAll('.sheet').forEach(sheet=>{
  const originalText=sheet.textContent;
  const walker=document.createTreeWalker(sheet,NodeFilter.SHOW_TEXT);
  const nodes=[];
  while(walker.nextNode()){
   const n=walker.currentNode,p=n.parentElement;
   if(!n.textContent.trim()||p.closest('.katex-mathml,script,style'))continue;
   if(p.closest('.katex')&&p.closest('svg'))continue;
   nodes.push(n);
  }
  nodes.forEach(n=>{
   const isMath=!!n.parentElement.closest('.katex');
   if(isMath)n.parentElement.classList.add('pen-math-glyph');
   const fragment=document.createDocumentFragment();
   n.textContent.split(/(\s+)/).forEach(word=>{
    if(!word.trim()){fragment.append(document.createTextNode(word));return;}
    const group=document.createElement('span');group.className='pen-word';
    for(const char of word){
     const glyph=document.createElement('span');glyph.className='pen-letter'+(/[0-9]/.test(char)?' pen-digit':'');glyph.textContent=char;
     glyph.style.setProperty('--pen-font','PersonalStudyPen');
     const y=(random()-.5)*(isMath?.012:.025),angle=(random()-.5)*(isMath?1.2:2),scale=.99+random()*.02;
     glyph.style.transform=`translateY(${y.toFixed(3)}em) rotate(${angle.toFixed(2)}deg) scaleX(${scale.toFixed(3)})`;
     glyph.style.opacity=(.96+random()*.04).toFixed(2);
     group.append(glyph);
    }
    fragment.append(group);
   });
   n.replaceWith(fragment);
  });
  if(sheet.textContent!==originalText)throw new Error('Handwriting must preserve every character');
  sheet.querySelectorAll('.sqrt svg').forEach(svg=>{
   // Slightly soften the rigid radical stroke without changing its extent.
   svg.style.transform='skewX(-1deg)';
   svg.style.transformOrigin='left bottom';
  });
  sheet.querySelectorAll('header,h2,th,td').forEach(rule=>{
   const faint=rule.tagName==='TD';
   const y1=(1.6+random()*.7).toFixed(2),y2=(1.5+random()).toFixed(2);
   const curve=(1.1+random()*1.4).toFixed(2);
   const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 4" preserveAspectRatio="none"><path d="M.6 ${y1} Q52 ${curve} 103 ${y2} T199.4 ${y1}" fill="none" stroke="${faint?'#d5d5d5':'#666'}" stroke-width="${faint?.45:.65}" stroke-linecap="round"/></svg>`;
   rule.style.borderBottomColor='transparent';
   rule.style.backgroundImage=`url("data:image/svg+xml,${encodeURIComponent(svg)}")`;
   rule.style.backgroundRepeat='no-repeat';
   rule.style.backgroundPosition='left bottom';
   rule.style.backgroundSize='100% 4px';
  });
 });
});
