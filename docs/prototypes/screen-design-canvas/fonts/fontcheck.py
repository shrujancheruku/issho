import sys,glob,os
from fontTools.ttLib import TTFont
vi="ĂăÂâĐđÊêÔôƠơƯưÀÁẢÃẠẰẮẲẴẶẦẤẨẪẬÈÉẺẼẸỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌỒỐỔỖỘỜỚỞỠỢÙÚỦŨỤỪỨỬỮỰỲÝỶỸỴàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ₫"
sets={'vi':vi,'cyr':'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюя','greek':'ΑΒΓΔαβγδλμπω','thai':'กขคงจ','kana':'あいうアイウ','han':'一緒人','arabic':'ابتث','hangul':'가나다','devanagari':'कखग'}
for f in sorted(glob.glob(sys.argv[1]+'/*.ttf')):
    t=TTFont(f,lazy=True); cm=t.getBestCmap()
    lic=[r.toUnicode() for r in t['name'].names if r.nameID==13][:1]
    cov={k:f"{sum(ord(c) in cm for c in s)}/{len(s)}" for k,s in sets.items()}
    miss=''.join(c for c in vi if ord(c) not in cm)
    print(os.path.basename(f), os.path.getsize(f)//1024,'KB glyphs',t['maxp'].numGlyphs, cov, 'missing vi:',miss[:30], '|', (lic[0][:60] if lic else ''))
