"""02_extract yardımcılarının testleri: başlık ve eleme sebebi."""
import importlib

from bs4 import BeautifulSoup

extract = importlib.import_module("scripts.02_extract")
CFG = {"extract": {"min_extracted_chars": 200, "replacement_char_max_ratio": 0.02}}


def test_site_suffix_is_dropped_only_when_page_heading_matches():
    html = BeautifulSoup('<html><h1 id="firstHeading"><span><i>d</i>-ary heap</span></h1></html>', "html.parser")
    assert extract.html_title(html, "d-ary heap - Wikipedia") == "d-ary heap"
    # h1 sekme başlığıyla örtüşmüyorsa başlık olduğu gibi kalır (site adı tahmin edilmez).
    other = BeautifulSoup("<html><h1>An Open Guide</h1><h1>Graphs</h1></html>", "html.parser")
    assert extract.html_title(other, "Algorithms - Big-O") == "Algorithms - Big-O"


def test_short_web_page_is_too_short_but_short_pdf_is_extraction_error():
    short = "Kısa ama gerçek bir madde. " * 5
    assert extract.failure_reason(short, "html", CFG)[0] == "too_short"
    assert extract.failure_reason(short, "pdf", CFG)[0] == "extraction_error"
    assert extract.failure_reason("   ", "html", CFG)[0] == "extraction_error"
    assert extract.failure_reason("", "pdf", CFG)[0] == "needs_ocr"


def test_last_edit_year_is_read_from_wiki_footer_in_both_languages():
    en = BeautifulSoup('<li id="footer-info-lastmod"> This page was last edited on 10 August 2026, at 11:19</li>',
                       "html.parser")
    tr = BeautifulSoup('<li id="footer-info-lastmod"> Sayfa en son 09.01, 8 Mayıs 2024 tarihinde değiştirildi.</li>',
                       "html.parser")
    assert extract.last_edit_year(en) == "2026"
    assert extract.last_edit_year(tr) == "2024"  # "09.01" saat, yıl sanılmaz
    assert extract.last_edit_year(BeautifulSoup("<p>Copyright 2019</p>", "html.parser")) == ""  # alt bilgi yok


def test_html_exponents_and_indices_are_marked_but_footnotes_are_not():
    html = BeautifulSoup('<p>2<sup>n</sup> ve log<sub>2</sub> n, x<sub>i+1</sub>, n<sup>2</sup>'
                         '<sup class="reference">[1]</sup><sup class="noprint Inline-Template">[citation needed]'
                         '</sup></p>', "html.parser")
    assert extract.mark_html_scripts(html) == 4
    assert html.get_text() == "2^n ve log_2 n, x_{i+1}, n^2[1][citation needed]"


def test_garbage_characters_fail_extraction():
    text = "a" * 900 + "�" * 100
    assert extract.failure_reason(text, "pdf", CFG)[0] == "extraction_error"
    assert extract.failure_reason("a" * 1000, "pdf", CFG) is None


def test_wikipedia_math_is_kept_as_tex():
    html = r"""<p>Quicksort takes <span class="mwe-math-element mwe-math-element-inline"
        data-mw='{"name":"math","body":{"extsrc":"O(n\\log n)"}}'><math alttext="{\displaystyle O(n\log n)}">
        <mi>O</mi></math><img alt="x"></span> comparisons.</p>
        <span class="mwe-math-element mwe-math-element-block"><math alttext="{\displaystyle T(n)=2T(n/2)+n}">
        </math></span>"""
    soup = BeautifulSoup(html, "html.parser")
    assert extract.replace_wiki_math(soup) == 2
    text = soup.get_text()
    assert r"takes $O(n\log n)$ comparisons." in text  # yazarın kaynağı (data-mw)
    assert "$$T(n)=2T(n/2)+n$$" in text  # data-mw yoksa alttext; \displaystyle sarmalayıcısı atılır


def test_empty_anchor_does_not_swallow_the_paragraph():
    html = ('<p><span class="anchor" id="Selection"></span>The secondary hash function should have '
            'several characteristics.</p>')
    soup = BeautifulSoup(html, "html.parser")
    assert extract.remove_empty_anchors(soup) == 1
    assert soup.get_text() == "The secondary hash function should have several characteristics."


def test_numbered_pseudocode_image_becomes_text():
    alt = "1 function countOccurrences(x, s) 2 set count to 0 3 for each character c in s 4 return count"
    html = f'<div class="wp-nocaption"><img src="a.png" alt="{alt}"></div><p><img alt="image"></p>'
    soup = BeautifulSoup(html, "html.parser")
    assert extract.pseudocode_images_to_text(soup) == 1  # "image" açıklamalı resim dokunulmaz
    assert soup.find("pre").get_text() == ("1 function countOccurrences(x, s)\n2 set count to 0\n"
                                           "3 for each character c in s\n4 return count")
    assert soup.find("img", alt="image") is not None


def test_numbers_inside_code_do_not_split_lines():
    assert extract.split_numbered_lines("1 set x to 3 2 return x") == ["1 set x to 3", "2 return x"]


def test_wiki_heading_box_is_opened_and_edit_link_dropped():
    html = ('<div class="mw-heading mw-heading2"><h2 id="History">History</h2>'
            '<span class="mw-editsection">[<a href="/w/index.php">edit</a>]</span></div><p>Text.</p>')
    soup = BeautifulSoup(html, "html.parser")
    assert extract.unwrap_wiki_headings(soup) == 1
    assert str(soup) == '<h2 id="History">History</h2><p>Text.</p>'


def test_fallback_id_span_does_not_swallow_turkish_heading():
    soup = BeautifulSoup('<h2 id="Kaynakça"><span id="Kaynak.C3.A7a" typeof="mw:FallbackId"></span>Kaynakça</h2>',
                         "html.parser")
    assert extract.remove_empty_anchors(soup) == 1
    assert str(soup) == '<h2 id="Kaynakça">Kaynakça</h2>'


def test_superscript_is_written_with_a_caret():
    assert extract.mark_superscript("2") == "^2"            # O(n2) -> O(n^2)
    assert extract.mark_superscript("n−1 ") == "^{n−1} "     # çok karakterli üs süslü parantezle, boşluk dışarıda
    assert extract.mark_superscript("′") == "′"              # asal işareti üs değildir
    assert extract.mark_superscript("  ") == "  "


def test_se_html_to_text_keeps_code_and_lists():
    html = ("<p>Use <code>heapq</code>:</p><pre><code>for i in range(3):\n    push(i)\n</code></pre>"
            "<ul><li>first</li><li>second</li></ul><p><img src='x.png'/>Done</p>")
    text = extract.se_html_to_text(html)
    assert "for i in range(3):\n    push(i)" in text
    assert "- first" in text and "- second" in text
    assert "Use heapq:" in text and "Done" in text and "x.png" not in text


def test_se_thread_text_has_title_question_and_answers():
    thread = {"title": "T", "body": "<p>Q</p>", "answers": [{"body": "<p>A1</p>"}, {"body": "<p>A2</p>"}]}
    assert extract.se_thread_text(thread) == "T\n\nQ\n\nAnswer:\nA1\n\nAnswer:\nA2\n"


def test_extract_stackexchange_thread_from_raw_json(tmp_path):
    import json
    path = tmp_path / "1.json"
    path.write_text(json.dumps({"id": 1, "title": " T ", "body": "<p>Q</p>", "date": "2015-03-01T10:00:00",
                                "answers": [{"body": "<p>A</p>"}]}), encoding="utf-8")
    result = extract.extract_document(path, "stackexchange", "", "pymupdf")
    assert result["text"] == "T\n\nQ\n\nAnswer:\nA\n"
    assert result["title"] == "T" and result["year"] == "2015"


def test_mkdocs_display_math_and_headerlinks(tmp_path):
    html = ("<html><head><title>Dijkstra</title></head><body><article><h1>Dijkstra Algorithm"
            "<a class=\"headerlink\" href=\"#x\">¶</a></h1>"
            "<p>" + "The algorithm keeps an array of distances for every vertex of the graph. " * 4 + "</p>"
            "<p>If the length of the current edge equals <span class=\"arithmatex\">$len$</span>, the code is:</p>"
            "<div class=\"arithmatex\">$$d[to] = \\min(d[to], d[v] + len)$$</div>"
            "<p>" + "After all such edges are considered, the current iteration ends and a new one starts. " * 4 + "</p>"
            "</article></body></html>")
    path = tmp_path / "dijkstra.html"
    path.write_text(html, encoding="utf-8")
    doc = extract.extract_document(path, "html", "", "")
    assert "$$d[to] = \\min(d[to], d[v] + len)$$" in doc["text"]
    assert "¶" not in doc["text"] and "display_math=1" in doc["detail"] and "headerlinks=1" in doc["detail"]


def test_sphinx_display_math_is_kept(tmp_path):
    html = ("<html><head><title>Logarithms</title></head><body><article><h1>Logarithms</h1>"
            "<p>" + "Logarithms are used frequently by programmers to analyse algorithms. " * 4 + "</p>"
            "<p>A useful identity to know is:</p>"
            "<div class=\"math notranslate nohighlight\">\n\\[2^{\\log n} = n\\]</div>"
            "<p>" + "To give some intuition for why this is true, take the log of both sides. " * 4 + "</p>"
            "</article></body></html>")
    path = tmp_path / "log.html"
    path.write_text(html, encoding="utf-8")
    doc = extract.extract_document(path, "html", "", "")
    assert "\\[2^{\\log n} = n\\]" in doc["text"] and "display_math=1" in doc["detail"]



def test_html_title_uses_tab_title_when_extractor_returns_site_name():
    soup = BeautifulSoup("<html><head><title>7.11. Binary Search Trees — CS3 Data Structures &amp; Algorithms</title>"
                         "</head><body><h1>CS3 Data Structures &amp; Algorithms</h1></body></html>", "html.parser")
    assert extract.html_title(soup, "CS3 Data Structures & Algorithms") == "7.11. Binary Search Trees"
    wiki = BeautifulSoup("<html><head><title>Quicksort - Wikipedia</title></head><body><h1>Quicksort</h1></body></html>",
                         "html.parser")
    assert extract.html_title(wiki, "Quicksort - Wikipedia") == "Quicksort"


def test_native_mathml_becomes_tex():
    html = ('<p>Merge sort runs in <math class="mwe-math-element mwe-math-element-inline"><mrow><mi>O</mi><mo>(</mo>'
            '<mi>n</mi><mi>log</mi><mo>&#x2061;</mo><mi>n</mi><mo>)</mo></mrow></math> time.</p>'
            '<dl><dd><math class="mwe-math-element mwe-math-element-inline"><mrow><mi>T</mi><mo>(</mo><mi>n</mi>'
            '<mo>)</mo><mo>=</mo><mn>2</mn><mi>T</mi><mo>(</mo><mfrac><mi>n</mi><mn>2</mn></mfrac><mo>)</mo><mo>+</mo>'
            '<msup><mi>n</mi><mn>2</mn></msup></mrow></math></dd></dl>')
    soup = BeautifulSoup(html, "html.parser")
    assert extract.replace_wiki_math(soup) == 2
    text = soup.get_text()
    assert "$O(n\\log n)$" in text
    assert "$$T(n)=2T(\\frac{n}{2})+n^2$$" in text


def test_wikibook_chapter_navigation_is_removed():
    soup = BeautifulSoup('<div class="mw-parser-output"><p><a href="/wiki/Algorithms">Top</a>,\nChapters:\n'
                         '<a>1</a>,\n<a class="mw-selflink selflink">2</a>,\n<i><a>A</a></i>\nPlease edit</p>'
                         '<p>Top, the first element of the stack, is returned.</p></div>', "html.parser")
    assert extract.remove_wikibook_navigation(soup) == 1
    assert soup.get_text(" ", strip=True) == "Top, the first element of the stack, is returned."
