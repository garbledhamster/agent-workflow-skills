# Inventory and transfer a book treatment

Start with the edition the reader opens. Identify the trim size, reading direction, scope and editable source. Ask which edition to use if the PDF and manuscript disagree. Keep an untouched copy of the source and a proof of its current layout. Use the normal print or export command of the host project.

## Inventory a rendered edition

Run from the skill directory with Python 3. The inventory command needs pdfplumber 0.11 or later in that Python environment. It reads an existing PDF locally and writes a JSON report alongside your project evidence. Give it a separate output path.

```sh
python scripts/book.py inventory book.pdf --out proof/inventory.json
python scripts/book.py inventory book.pdf --pages 1,3-5 --out proof/sample.json
```

Pair the report with a rendered view of every page in scope. Use the PDF viewer at single-page and facing-page sizes. With Poppler installed, `pdftoppm -png -r 100 book.pdf proof/page` makes a page image set in an existing proof folder.

| Inspect | Record |
| --- | --- |
| Coverage | Expected cover, front matter, contents, chapter openers, continuations, figures, tables, index and back matter. Mark each present, outside scope, absent from the edition or uninspected. Cite pages. |
| Type and hierarchy | Page dimensions, title and section levels, body type and leading, paragraph indents, ink colors and distinctions between captions and prose. Compare the measured fonts and line boxes with the source styles. |
| Geometry | Inner, outer, top and bottom margins, binding side, alignment, column width and transitions across a spread. The report measures visible body ink. A short last line or chapter ending can make an ink margin larger than its design margin. |
| Repeated treatments | Look at each page edge. Identify where heads alternate, where a folio changes sides, and where either is intentionally absent. The outer 7% bands are initial candidates. Adjust `--band` to fit the edition and verify visually. |
| Breaks and assets | Read across each turn to catch missing words, detached headings, clipped art, crowded captions, lonely lines or excess space. Record which item needs a change and what the reader encounters there. |

The JSON includes inspected and skipped page numbers, fonts and character counts, text colors, raster and vector object counts, line boxes and page-edge candidates. For a scanned page, a full-page image may be the only object with useful content. Open its image and inspect manually. A zero count of characters outside the page says nothing about overlapping text or a clip path.

## Refill the Shelf Notes original

Shelf Notes is a neutral 6 × 8½ inch chapter treatment. Its chapter label and fine rule mark the opening. The short running head, folio and mirrored inner margin help the reader stay oriented across subsequent pages. The editable original is [template.html](../examples/book/template.html). The [sample opener](../examples/book/preview.png) shows it with the [original chapter](../examples/book/original.json). The [new chapter](../examples/book/transfer.json) supplies a longer title, new prose and four sections. All three sources and the sample preview were created for redistribution with this example. Fonts come from the reader's system.

For a named request, open the saved source and preview before applying it. A new installation can reproduce the treatment with Python 3 and a Chromium browser that supports CSS page margin boxes. HTML generation uses the standard library. PDF printing auto-detects Chromium, Chrome or Edge. Supply `--browser "/path/to/executable"` if necessary.

```sh
python scripts/book.py render examples/book/original.json --html proof/original.html --pdf proof/original.pdf
python scripts/book.py render examples/book/transfer.json --html proof/transfer.html --pdf proof/transfer.pdf
python scripts/book.py inventory proof/transfer.pdf --chapter examples/book/transfer.json --out proof/transfer.json
```

To apply the treatment to your own chapter, copy the source JSON. Set `book`, `label`, `title` and a short `running` title, then supply the body as ordered pairs such as `["h2", "By the window"]` or `["p", "Your paragraph."]`. Body and heading text are escaped. For an authorized design variation, copy the template and pass `--template path/to/variation.html`. Use the original template again to restore its defaults. Leave off `--pdf` for a continuous HTML reading copy. Recheck pagination in the PDF.

Each chapter prints as its own document starting on page one. For a continuous multi-chapter book, apply the choices in that book's layout system and check its actual full-edition pagination. Screen readers, EPUB flow, right-to-left reading, vertical type and printer imposition each need their own inspection when relevant.

## Inspect the transfer

Compare the original and fresh chapter at the same trim and zoom. Identify a whole heading in the long title, the next section title and its following lines, one page turn, the alternating heads and the last paragraph. Check the folios in page order. `--chapter` compares the normalized extracted body with the entire source, and reports expected heads and folios for this template. Open the JSON and inspect each result. Keep every mismatch open until you can reproduce it or explain the extraction difference.

If the print engine omits the running elements, inspect its PDF output and record the missing support. If a heading leaves one word on its last line, try balancing the heading and rerender the same text. Save matched proof images with the content and trim held constant. Expose the page image inline for a remaining choice such as title spacing. Record the editor's preference only once they choose.
