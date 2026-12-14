"""Transcribe the supplied personal PDF through an editable, line-based source."""
from pathlib import Path
import html,re,json,hashlib
root=Path(__file__).resolve().parents[1]
raw=(root/'content/final-personal.txt').read_text(encoding='utf8')
old=(root/'formula-sheet-final.html').read_text(encoding='utf8')
head=old.split('<main>')[0].replace('?v=final4','?v=personal-final1')
head=head.replace('Final · Lectures 10–16 · ONE Letter side · print at 100%','Personal mock-final content · ONE Letter side · print at 100%')
head=head.replace('downloads/final-source-audit.md','downloads/personal-final-source-audit.md')
def inline(s):
    s=html.escape(s,quote=False)
    return re.sub(r'\[\[\s*(.*?)\s*\]\]',r'<mark>\1</mark>',s)
columns=[];sections=[];parts=[];step_counts={};active=None
for col in raw.split('@@COLUMN')[1:]:
    out=[];opened=False;group=False
    for line in col.strip().splitlines():
        if line.startswith('## '):
            if group:out.append('</p>');group=False
            if opened:out.append('</section>')
            title=line[3:];qid=title.split()[0];sections.append(qid)
            out.append(f'<section data-source="Personal-PDF:{qid}"><h2>{inline(title)}</h2>');opened=True
        elif line.startswith('### '):
            if group:out.append('</p>');group=False
            title=line[4:];active=title.split()[0];parts.append(active);step_counts[active]=0
            out.append(f'<h3>{inline(title)}</h3>')
        elif line=='@@GRAPH':
            if group:out.append('</p>');group=False
            out.append('<img class="hedge-sketch" src="assets/personal-hedge-sketch.svg" alt="P and L versus stock move from minus 5 to plus 5: original O, delta-only H, delta-gamma F. Original peaks left of zero; H peaks at zero; F is flat."/>')
        elif line.strip():
            if not group:out.append('<p>');group=True
            else:out.append('<br>')
            match=re.match(r'(\d+)\|(.*)',line)
            if match:
                step_counts[active]+=1
                out.append(f'<span class="step-label">Step<span class="step-number">{match[1]}</span></span> '+inline(match[2]))
            elif line.startswith('! '):out.append('<span class="trap-label">!</span> '+inline(line[2:]))
            else:out.append(inline(line))
    if group:out.append('</p>')
    if opened:out.append('</section>')
    columns.append('<div class="column">'+''.join(out)+'</div>')
notation=r'$S,S_0$ spot, initial · $K$ strike · $r$ continuous risk-free rate · $\mu$ actual drift · $\sigma$ annual volatility · $\tau=T-t$ years left · months/12 or days/365 · $N=\Phi$ left-tail CDF · $\phi$ density · $+$ buy · $-$ short'
header='<header><b>FM9578A Mock Final</b><span>Q1–3 Processes · Q4–5, 9 Pricing · Q6–7 Hedging · Q8, 10 Insurance and rebalancing · Step by step · ! Trap</span></header>'
body='<main><article class="sheet personal-content" id="final-sheet">'+header+'<div class="notation-strip">'+inline(notation)+'</div><div class="columns">'+''.join(columns)+'</div></article></main></body></html>'
(root/'formula-sheet-final.html').write_text(head+body,encoding='utf8')
manifest={'source':'FM9578A-Personal.pdf','pages':1,'questions_in_order':sections,'subparts':parts,'step_counts':step_counts,'total_numbered_steps':sum(step_counts.values()),'trap_notes':sum(x.startswith('! ') for x in raw.splitlines()),'graph_count':1,'content_sha256':hashlib.sha256(raw.encode()).hexdigest()}
(root/'downloads/personal-final-content-map.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print('Built',len(columns),'columns,',len(sections),'questions,',len(parts),'subparts,',sum(step_counts.values()),'steps.')
