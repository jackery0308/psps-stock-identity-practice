# PSPS Stock Identity Practice

Free, fictional retail migration exercise from the [PSPS Demo Lab](https://psps-demo-lab.jack-pang-9300.chatgpt.site/stock). This source-only edition runs on a computer without an internet connection and has no subscription, data entry, login, upload, API, inventory integration or payment.

## Practice

1. Download and extract this repository (Code → Download ZIP).
2. Open `index.html` in your browser. Switch to Bahasa Melayu or 简体中文 at the top.
3. Open both sample count explanations. **00108** (sage bottle) and **108** (coral bottle) are distinct SKUs. 12 on hand − 4 reserved = 8 for review, not an authorised stock release. Uncounted or mismatched stock stays on hold.
4. Open the included A4 Code 128 PDF. Print at 100%, not fit-to-page. Scan one isolated card at a time into an empty text editor, not a real POS or spreadsheet. Check the two distinct strings and the rotated label.
5. If a spreadsheet removes leading zeroes, format a fresh column as Text before entering or importing IDs and repeat with fictional data.

If your browser restricts local file styling or PDF navigation, run `python -m http.server 8000 --bind 127.0.0.1` from this folder and open `http://127.0.0.1:8000`. Stop with Ctrl+C when finished. No internet connection is required.

## Checks

`python -m unittest discover -s tests -v` verifies static file references, the no-script/no-form guard, the three language pages, fictional SKU strings, and the PDF checksum using only Python's standard library.

This is a training sample, not a scanner compatibility guarantee, migration/import/stock-reconciliation engine, or production integration. Actual hardware, print scaling, spreadsheet import, and merchant inventory need an independent safe rehearsal. No actual customer, stock or payment records are included.

Optional browser smoke: install Playwright for Python and its Chromium browser in a test environment, then run `python tests/browser_smoke.py`. Set `CHROMIUM_EXECUTABLE` if you already have a compatible Chromium executable. The smoke opens the three pages directly with networking disabled and again via loopback HTTP, at 375px and 1440px, checks the language links, keyboard activation of both explanations, stylesheet, PDF URL and the absence of outside requests. It does not test a real reader or scanner.
