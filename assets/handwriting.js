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
   if(p.closest('.katex')&&!p.matches('.mathnormal,.mathit,.mord'))continue;
   nodes.push(n);
  }
  nodes.forEach(n=>{
   const fragment=document.createDocumentFragment();
   n.textContent.split(/(\s+)/).forEach(word=>{
    if(!word.trim()){fragment.append(document.createTextNode(word));return;}
    const group=document.createElement('span');group.className='pen-word';
    for(const char of word){
     const glyph=document.createElement('span');glyph.className='pen-letter';glyph.textContent=char;
     const y=(random()-.5)*.055,angle=(random()-.5)*5.5,scale=.96+random()*.08;
     glyph.style.transform=`translateY(${y.toFixed(3)}em) rotate(${angle.toFixed(2)}deg) scaleX(${scale.toFixed(3)})`;
     glyph.style.opacity=(.87+random()*.13).toFixed(2);
     group.append(glyph);
    }
    fragment.append(group);
   });
   n.replaceWith(fragment);
  });
  if(sheet.textContent!==originalText)throw new Error('Handwriting must preserve every character');
 });
});
