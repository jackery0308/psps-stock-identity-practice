from html.parser import HTMLParser
from pathlib import Path
import hashlib
import unittest
ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags=[]
        self.links=[]
        self.language=None
    def handle_starttag(self,tag,attrs):
        self.tags.append(tag)
        a=dict(attrs)
        if tag=="html":
            self.language=a.get("lang")
        for key in ("href","src","action","poster","srcset"):
            if key in a:
                self.links.append(a[key])
class SampleTests(unittest.TestCase):
    def test_pages(self):
        for name,lang in {"index.html":"en","ms.html":"ms","zh.html":"zh-Hans"}.items():
            with self.subTest(name=name):
                s=(ROOT/name).read_text(encoding="utf-8")
                p=Page()
                p.feed(s)
                self.assertEqual(p.language,lang)
                self.assertNotIn("script",p.tags)
                self.assertNotIn("form",p.tags)
                self.assertNotIn("iframe",p.tags)
                self.assertNotIn("input",p.tags)
                self.assertEqual(p.tags.count("main"),1)
                self.assertEqual(p.tags.count("details"),2)
                self.assertIn("connect-src 'none'",s)
                self.assertIn("form-action 'none'",s)
                self.assertEqual(set(p.links),{"style.css","index.html","ms.html","zh.html","stock-practice-labels-scale.pdf"})
                for link in p.links:
                    self.assertTrue((ROOT/link).is_file(),link)
                for sku in ("00108","108","00109"):
                    self.assertIn(f'<p class="sku">{sku}</p>',s)
    def test_css(self):
        s=(ROOT/"style.css").read_text().lower()
        self.assertNotIn("url(",s)
        self.assertNotIn("@import",s)
    def test_practice_pdf(self):
        b=(ROOT/"stock-practice-labels.pdf").read_bytes()
        self.assertTrue(b.startswith(b"%PDF-"))
        self.assertEqual(hashlib.sha256(b).hexdigest(),"8f4826de493e9ba479b6acd572668365fd046a264f0d8db614f4b01244d26580")
    def test_scale_practice_pdf(self):
        b=(ROOT/"stock-practice-labels-scale.pdf").read_bytes()
        self.assertTrue(b.startswith(b"%PDF-"))
        self.assertEqual(hashlib.sha256(b).hexdigest(),"4e791a1290c4dd60ad6a5ca6a44371bf729ea3ca7942ae4d6bb3945bf5034aba")
if __name__=="__main__":
    unittest.main()
