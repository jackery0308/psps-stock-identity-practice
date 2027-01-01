"""Optional exact PDF geometry and label-render comparison (requires Poppler/Pillow/pypdf)."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from pypdf import PdfReader
from PIL import Image, ImageChops

ROOT=Path(__file__).resolve().parents[1]
original=ROOT/'stock-practice-labels.pdf'
candidate=ROOT/'stock-practice-labels-scale.pdf'
mm=72/25.4
a,b=PdfReader(original),PdfReader(candidate)
assert len(a.pages)==len(b.pages)==1
p=b.pages[0]
assert p.rotation==0
assert abs(float(p.mediabox.width)-210*mm)<.01
assert abs(float(p.mediabox.height)-297*mm)<.01
assert not p.get('/Annots', [])
ops=p.get_contents().operations
segments=[]
for i,(xy,op) in enumerate(ops[:-1]):
    axy,other=ops[i+1]
    if op==b'm' and other==b'l':
        segments.append(tuple(map(float,xy+axy)))
left,top=146*mm,264*mm
right,bottom=left+50*mm,top-30*mm
for expected in ((left,top,right,top),(right,top,right,bottom)):
    assert any(max(abs(x-y) for x,y in zip(s,expected))<.001 for s in segments),expected
assert '50 mm' in p.extract_text() and '30 mm' in p.extract_text()
with TemporaryDirectory() as td:
    for dpi in (150,300):
        old,new=Path(td)/f'old{dpi}',Path(td)/f'new{dpi}'
        for path,out in ((original,old),(candidate,new)):
            subprocess.run(['pdftoppm','-r',str(dpi),'-singlefile','-png',str(path),str(out)],check=True)
        oldimg=Image.open(old.with_suffix('.png')).convert('RGB')
        newimg=Image.open(new.with_suffix('.png')).convert('RGB')
        assert oldimg.size==newimg.size
        diff=ImageChops.difference(oldimg,newimg)
        rect=diff.getbbox()
        assert rect is not None and 145<=rect[0]*25.4/dpi and rect[2]*25.4/dpi<=198
        assert rect[3]*25.4/dpi<68
        assert diff.crop((0,int(72*dpi/25.4),oldimg.width,oldimg.height)).getbbox() is None
        print(f'PASS {dpi} dpi: only header gauge changed; all four barcode cards identical')
print('PASS PDF A4; exact 50 mm and 30 mm vector geometry; no interactive annotations')
