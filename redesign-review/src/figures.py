"""Original, illustrative artifacts. No school records."""
from content import UDD, MATH, UNIT, BALL

def text(x,y,s,size=17,ink='#161715',anchor='middle'):
    return f'<text x="{x}" y="{y}" fill="{ink}" text-anchor="{anchor}" font-size="{size}">{s}</text>'

def draw():
    ink,red,sea,paper='#161715','#ad170d','#246561','#faf6eb'
    # Word sort, with one tile being moved.
    words=''
    for x,label,tiles in [(38,'NOUN',['river','kite']),(191,'VERB',['draw','jump']),(344,'ADJECTIVE',['blue','quiet'])]:
        words+=f'<path d="M{x} 66h130" stroke="{ink}" stroke-width="3"/>'+text(x+65,54,label)
        for n,t in enumerate(tiles):
            y=83+60*n
            fill=red if t=='jump' else paper
            move='translate(-18 14) rotate(-6 256 165)' if t=='jump' else ''
            words+=f'<g transform="{move}"><rect x="{x+5}" y="{y}" width="120" height="46" fill="{fill}" stroke="{ink}" stroke-width="2"/>'+text(x+65,y+31,t,24,'white' if t=='jump' else ink)+'</g>'
    words+='<path d="M264 186l6 45 9-12 10 16 9-6-10-15 15-2Z" fill="#fff" stroke="#161715" stroke-width="3"/>'
    paths=''
    for x,t in [(52,'8'),(188,'9'),(324,'10'),(460,'IB')]:
        paths+=text(x,39,t,19)
    for y0,y1,y2,y3,c,k in [(82,86,80,82,sea,37),(187,170,167,173,ink,28),(114,118,140,147,red,14),(153,139,110,116,sea,12),(205,205,194,196,ink,8),(132,191,203,131,red,6)]:
        paths+=f'<path d="M52 {y0} C120 {y0} 120 {y1} 188 {y1} S256 {y2} 324 {y2} S392 {y3} 460 {y3}" stroke="{c}" stroke-width="{k}" fill="none" opacity=".87"/>'
    for x in [52,188,324,460]:
        paths+=f'<path d="M{x} 59v153" stroke="{ink}" stroke-width="7"/>'
    paths+=text(256,241,'FICTIONAL PATHWAYS',14)
    unit=f'<rect x="83" y="16" width="346" height="224" fill="{paper}" stroke="{ink}" stroke-width="2"/>'
    for y,t,size,color in [(49,'RATIOS &amp; SCALE',24,ink),(87,'What stays the same?',19,red),(119,'Enlarge a floor plan.',18,ink),(151,'Compare two drawings.',18,ink),(183,'How could we check?',19,red)]:
        unit+=text(108,y,t,size,color,'start')
    unit+='<path d="M108 60H404M108 199H404" stroke="#171715" stroke-width="2"/><path d="M350 152h45v-60zM372 152h23v-30z" fill="none" stroke="#206762" stroke-width="3"/>'
    unit+=text(256,224,'FICTIONAL UNIT DRAFT',14)
    balls=f'''<g fill="none" stroke="{ink}" stroke-width="3">
    <path d="M256 17v27m-6-6 6 6 6-6" stroke="{red}"/>
    <circle cx="256" cy="76" r="25" fill="{paper}"/>
    <path d="M236 61q22 12 18 39m9-47q-5 26 15 36" stroke="{sea}"/>
    <circle cx="256" cy="160" r="56" fill="{paper}"/>
    <path d="M200 160h112m-56-56v112m-45-90q50 32 24 86m66-86q-50 32-24 86"/>
    <path d="M158 219h196" stroke-width="2"/></g>'''
    return {BALL:('two-ball-drop','A tennis ball above a basketball in the two-ball drop.',balls),
            UDD:('word-sort','Illustrative word sort with “jump” moving into the verb column.',words),
            MATH:('paths','Fictional course paths from grade 8 to IB, with branches and crossings.',paths),
            UNIT:('unit','Fictional one-page unit on ratios and scale, asking how to check a floor plan.',unit)}

def save(folder):
    for name,_,code in draw().values():
        (folder/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 256" font-family="Helvetica,Arial,sans-serif" font-weight="bold"><rect width="512" height="256" fill="#e9e5d9"/>{code}</svg>')

