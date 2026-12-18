# Renderer and atlas

The bundled renderer is optional. It requires Python 3, Pillow, ReportLab and PyMuPDF. Install them in an appropriate environment with `python -m pip install Pillow reportlab pymupdf`. From the skill folder:

```
python scripts/render.py examples/example.json --output /path/to/output
python scripts/render.py examples/example.json --output /path/to/guide --view guide --dpi 144
```

Each call writes PDF, PNG, and a JSON measurement report using the output stem. Default PNG is 300 DPI with matching metadata; `--dpi` changes it. PDF dimensions are in points and the title is searchable. The page image is rasterized from the PDF. PDF/PNG use the exact requested page dimensions; the printer's own printable area is separate. Inputs remain unchanged. Output files are staged first so a rendering error leaves previous outputs intact. Avoid reusing a stem concurrently.

JSON uses `title`, `page` with numeric `width`, `height`, `unit` (`in`, `mm`, `pt`), `layout`, `style` and `slots`. Relative image paths resolve from the spec. Colors are `#RRGGBB`. Style supports `background`, `background_image` (optional image covering page), `ink`, `accent`, `title_font` (Helvetica, Helvetica-Bold, Times-Bold, Courier-Bold), and `title_size` in points. Background images can obscure text; inspect them. Fonts are PDF built-ins and have limited character coverage; use another workflow for unsupported scripts.

`slots` maps IDs to `{ "image": "path.png", "fit": "contain" }`; use `cover` to crop to the slot. Transparency is preserved, each slot clips to its rectangle, and contain/cover center the image. Prepare separately cropped assets for more precise framing. Presets use `hero`, then `slot-1` and so on; inspect the proof or guide for IDs. Custom layout requires a `geometry` object keyed by slot ID, each `{ "x": 0.1, "y": 0.2, "width": 0.3, "height": 0.4, "z": 1 }`. These are page fractions, measured from top left. Slots must fit the page; larger z draws later, ties sort by ID. Overlaps are allowed and reported with areas in square points. Check that they are intentional. Slot margins exclude title and do not assert a printer safe area. Set custom positions to meet the printer's actual requirements. The JSON reports both normalized and physical geometry, source effective DPI, and all slot overlaps. Images do not gain detail from a higher output DPI.

The five views are `wireframe`, `guide`, `anatomy`, `populated` and `clean`. Guide labels show dimensions, positions, and z; the JSON is the precise companion. The clean view is an editable visual blueprint, while the JSON geometry is the reusable recipe. The atlas is a combined 50-page PDF: five views per recipe in the order listed in SKILL.md. Preview one page in a PDF reader or export a page with PyMuPDF. Regenerate the atlas and sample using `python scripts/make_atlas.py`. The included original sample character is drawn by that script from simple geometric shapes; it uses no source photos or third-party artwork. The atlas and character may be reused with this package. Generated outputs are yours subject to the rights of your own inputs.

In anatomy views, hero is the focal portrait; support shows a pose or a related detail; detail usually carries expressions or small studies. The title identifies the subject, and negative space separates groups. The guide prints slot margins and overlap names; its JSON reports every pair and precise area. The original procedural examples include distinct expressions and simple arm variations. Regeneration writes the bundled atlas and sample images; `--help` only displays help.

Guide and anatomy diagrams show the layout at reduced scale above a numbered legend; the measurements describe the actual page, not the reduced diagram. Numbered markers are drawn after the boxes so overlaps do not erase labels. These two visual views support up to 12 slots; for larger custom layouts use the complete JSON proof or divide the diagram into smaller views.
