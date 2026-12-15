import sys,os,io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
R="U+0000-024F,U+0259,U+02B0-02FF,U+0300-036F,U+1E00-1EFF,U+2000-206F,U+20A0-20CF,U+2100-214F,U+2190-21FF,U+2212,U+2215,U+FEFF,U+FFFD"
uni=subset.parse_unicodes(R)
d=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
jobs=[('DelaGothicOne-Regular.ttf',None),('BeVietnamPro-Medium.ttf',None),('BeVietnamPro-Bold.ttf',None),
('Inter[opsz,wght].ttf',500),('Inter[opsz,wght].ttf',700),('NotoSans[wdth,wght].ttf',500),('NotoSans[wdth,wght].ttf',700),
('MPLUS2[wght].ttf',500),('MPLUS2[wght].ttf',700),('MPLUS1[wght].ttf',500),('ZenKakuGothicNew-Medium.ttf',None)]
for f,w in jobs:
    t=TTFont(os.path.join(d,f))
    if w:
        loc={'wght':w}
        if 'fvar' in t:
            for a in t['fvar'].axes:
                if a.axisTag=='opsz': loc['opsz']=14
                if a.axisTag=='wdth': loc['wdth']=100
        t=instancer.instantiateVariableFont(t,loc)
    o=subset.Options(); o.layout_features=['*']; o.name_IDs=['*']; o.notdef_outline=True
    s=subset.Subsetter(o); s.populate(unicodes=uni); s.subset(t)
    name=f.split('[')[0].replace('.ttf','')+(f'-{w}' if w else '')
    p=os.path.join(out,name+'.ttf'); t.save(p)
    t.flavor='woff2'; q=os.path.join(out,name+'.woff2'); t.save(q)
    print(f"{name:28} ttf {os.path.getsize(p)//1024:4} KB  woff2 {os.path.getsize(q)//1024:4} KB")
