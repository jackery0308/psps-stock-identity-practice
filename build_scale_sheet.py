"""Generate the calibrated fictional A4 scanner practice sheet (no network)."""
from pathlib import Path
from io import BytesIO
import hashlib
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT / 'stock-practice-labels.pdf'
TARGET = ROOT / 'stock-practice-labels-scale.pdf'
ORIGINAL_SHA = '8f4826de493e9ba479b6acd572668365fd046a264f0d8db614f4b01244d26580'

def main():
    data = ORIGINAL.read_bytes()
    if hashlib.sha256(data).hexdigest() != ORIGINAL_SHA:
        raise ValueError('Unexpected original label sheet')
    src = PdfReader(BytesIO(data))
    page = src.pages[0]
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    if len(src.pages) != 1 or abs(w-210*mm) > .01 or abs(h-297*mm) > .01 or page.rotation:
        raise ValueError('Expected unrotated A4')
    # Use only the previously blank space in the page header, far above the labels.
    left, top = 146*mm, 264*mm
    right, bottom = left + 50*mm, top - 30*mm
    buf = BytesIO()
    c = Canvas(buf, pagesize=(w,h), invariant=1, pageCompression=0)
    c.setStrokeColorRGB(0.10,0.17,0.17)
    c.setFillColorRGB(0.10,0.17,0.17)
    c.setLineWidth(.7)
    c.line(left,top,right,top)
    c.line(right,top,right,bottom)
    # Tick centers are the measuring endpoints (not the outside of the ink).
    tick=1.7*mm
    c.line(left,top-tick,left,top+tick)
    c.line(right-tick,top,right+tick,top)
    c.line(right-tick,bottom,right+tick,bottom)
    c.setFont('Helvetica-Bold',10)
    c.drawCentredString((left+right)/2,top+3.5*mm,'50 mm')
    c.drawRightString(right-3*mm,(top+bottom)/2,'30 mm')
    c.setFont('Helvetica',8)
    c.drawString(left, bottom+3*mm,'Measure tick to tick.')
    c.showPage()
    c.save()
    buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    writer = PdfWriter()
    writer.add_page(page)
    writer.add_metadata({'/Title':'PSPS Demo Lab - fictional labels with print size gauge','/Author':'PSPS Demo Lab'})
    with TARGET.open('wb') as f:
        writer.write(f)
    print(TARGET.name, hashlib.sha256(TARGET.read_bytes()).hexdigest())

if __name__ == '__main__':
    main()
