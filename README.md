# PSPS Stock Identity Practice

Free, fictional retail migration exercise from the [PSPS Demo Lab](https://psps-demo-lab.jack-pang-9300.chatgpt.site/stock). This source-only edition runs on a computer without an internet connection and has no subscription, data entry, login, upload, API, inventory integration or payment.

## Practice

1. Download and extract this repository (Code → Download ZIP).
2. Open `index.html` in your browser. Switch to Bahasa Melayu or 简体中文 at the top.
3. Open both sample count explanations. **00108** (sage bottle) and **108** (coral bottle) are distinct SKUs. 12 on hand − 4 reserved = 8 for review, not an authorised stock release. Uncounted or mismatched stock stays on hold.
4. Open the [A4 Code 128 sheet with a same-page size gauge](stock-practice-labels-scale.pdf). Print on A4 at 100%/Actual size, not fit-to-page. Measure the horizontal 50 mm line and vertical 30 mm line between the tick centers using a ruler (the upper-right intersection is shared). If either differs by more than about 1 mm, recheck the paper size and scaling and reprint before evaluating the scanner. This is a practical screening check, not a calibration certificate. Scan one isolated card at a time into an empty text editor, not a real POS or spreadsheet. Check the two distinct strings and the rotated label. The [original ungauged sheet](stock-practice-labels.pdf) from the online demo is unchanged.
5. Try the spreadsheet handoff below with the fictional CSV, even without a scanner.

If your browser restricts local file styling or PDF navigation, run `python -m http.server 8000 --bind 127.0.0.1` from this folder and open `http://127.0.0.1:8000`. Stop with Ctrl+C when finished. No internet connection is required.

## Spreadsheet handoff (fictional only)

- **Typing or scanning into a spreadsheet:** prepare a new, empty SKU column as Text before entering the values. First check the scanner in a plain-text editor as described above.
- **Opening an existing CSV:** keep the original untouched. In desktop Excel, choose Data → From Text/CSV and open Transform Data (or Edit, depending on your version). In Power Query, replace or remove the automatically applied numeric type conversion for the SKU column, then set that column to Text before loading. Check the preview has both `00108` and `108`. Merely formatting the worksheet after import, or displaying padded numbers, cannot demonstrate the original identifiers survived.
- Use [the disposable fictional CSV](spreadsheet-practice.csv). Save or export a **separate CSV copy**; open that copy in a plain-text editor (not a spreadsheet) and confirm the two exact SKU values still correspond to these counts:

```csv
SKU,Counted
00108,2
108,3
```

If both become `108`, or a count moves to the wrong SKU, discard the copy and restart from the untouched source. Do not guess missing zeroes. Other spreadsheet apps may have different menus: choose Text for identifiers during import and check the exported file the same way. This two-row exercise is not an inventory file, migration template or POS input.

These instructions follow [Microsoft's import guidance](https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers) and [its explanation of automatic type detection](https://learn.microsoft.com/en-us/power-query/data-types#automatic-detection-of-column-data-type-and-headers). They have not been tested on a desktop Excel installation or real scanner here.

## Checks

`python -m unittest discover -s tests -v` verifies static file references, the no-script/no-form guard, the three language pages, fictional SKU strings, and both PDF checksums using only Python's standard library.

This is a training sample, not a scanner compatibility guarantee, migration/import/stock-reconciliation engine, or production integration. Actual hardware, print scaling, spreadsheet import, and merchant inventory need an independent safe rehearsal. No actual customer, stock or payment records are included.

Optional browser smoke: install Playwright for Python and its Chromium browser in a test environment, then run `python tests/browser_smoke.py`. Set `CHROMIUM_EXECUTABLE` if you already have a compatible Chromium executable. The smoke opens the three pages directly with networking disabled and again via loopback HTTP, at 375px and 1440px, checks the language links, keyboard activation of both explanations, stylesheet, PDF URL and the absence of outside requests. It does not test a real reader or scanner.

Optional PDF reproducibility: with Python ReportLab 4.4.10 and pypdf 6.21.4, run `python build_scale_sheet.py`. The overlay adds only the two physical lengths and instructions to the original vector PDF. For geometry and 150/300 dpi raster comparison, install Pillow plus Poppler (`pdftoppm`) and run `python tests/verify_scale_pdf.py`. The label area must render pixel-identically to the original at both resolutions. Actual printer, ruler and scanner results still need a real-device check.
