import importlib

download = importlib.import_module("scripts.01_download")

SE_CFG = {"tags": ["algorithms", "sorting"], "min_question_score": 2, "min_answer_score": 2, "max_answers": 2,
          "site_url": "https://cs.stackexchange.com"}

POSTS = """<?xml version="1.0" encoding="utf-8"?>
<posts>
  <row Id="1" PostTypeId="1" Score="5" AcceptedAnswerId="12" Title="Why is quicksort O(n^2)?"
       Body="&lt;p&gt;Worst case?&lt;/p&gt;" Tags="|sorting|" CreationDate="2015-03-01T10:00:00" />
  <row Id="10" PostTypeId="2" ParentId="1" Score="9" Body="&lt;p&gt;High score&lt;/p&gt;" />
  <row Id="11" PostTypeId="2" ParentId="1" Score="1" Body="&lt;p&gt;Low score&lt;/p&gt;" />
  <row Id="12" PostTypeId="2" ParentId="1" Score="3" Body="&lt;p&gt;Accepted&lt;/p&gt;" />
  <row Id="13" PostTypeId="2" ParentId="1" Score="4" Body="&lt;p&gt;Third&lt;/p&gt;" />
  <row Id="2" PostTypeId="1" Score="1" Title="Low question" Body="x" Tags="&lt;algorithms&gt;" CreationDate="2016" />
  <row Id="20" PostTypeId="2" ParentId="2" Score="8" Body="y" />
  <row Id="3" PostTypeId="1" Score="9" Title="Off topic" Body="x" Tags="|automata|" CreationDate="2016" />
  <row Id="30" PostTypeId="2" ParentId="3" Score="8" Body="y" />
  <row Id="4" PostTypeId="1" Score="9" Title="No good answer" Body="x" Tags="&lt;algorithms&gt;" CreationDate="2017" />
  <row Id="40" PostTypeId="2" ParentId="4" Score="0" Body="y" />
</posts>
"""


def test_se_tags_reads_both_formats():
    assert download.se_tags("<a><b-c>") == {"a", "b-c"}
    assert download.se_tags("|a|b-c|") == {"a", "b-c"}


def test_select_se_threads_applies_tags_scores_and_answer_order(tmp_path):
    posts = tmp_path / "Posts.xml"
    posts.write_text(POSTS, encoding="utf-8")
    threads = download.select_se_threads(posts, SE_CFG)
    # 2: soru puanı düşük, 3: etiket alan dışı, 4: eşiği geçen cevap yok
    assert [t["id"] for t in threads] == [1]
    # kabul edilen cevap önce, sonra puana göre; düşük puanlı (11) yok; en fazla 2 cevap
    assert [a["id"] for a in threads[0]["answers"]] == ["12", "10"]


def test_select_se_threads_drops_questions_with_out_of_scope_tags(tmp_path):
    posts = tmp_path / "Posts.xml"
    posts.write_text(POSTS.replace('Tags="|sorting|"', 'Tags="|sorting|np-complete|"'), encoding="utf-8")
    assert download.select_se_threads(posts, SE_CFG)[0]["id"] == 1
    assert download.select_se_threads(posts, {**SE_CFG, "exclude_tags": ["np-complete"]}) == []


def test_select_se_threads_keeps_accepted_answer_below_score_threshold(tmp_path):
    posts = tmp_path / "Posts.xml"
    posts.write_text(POSTS.replace('AcceptedAnswerId="12"', 'AcceptedAnswerId="11"'), encoding="utf-8")
    assert [a["id"] for a in download.select_se_threads(posts, SE_CFG)[0]["answers"]] == ["10", "13"]
    cfg = {**SE_CFG, "accepted_answer_min_score": 0}
    assert [a["id"] for a in download.select_se_threads(posts, cfg)[0]["answers"]] == ["11", "10"]


def test_validate_requires_7z_archive_for_stackexchange():
    sources = {"cs_stackexchange": {}}
    row = {"source_name": "cs_stackexchange", "type": "stackexchange", "url_or_title": "https://x/y.zip",
           "include_glob": "", "max_files": "", "pages": ""}
    assert download.validate([row], sources)
    assert not download.validate([{**row, "url_or_title": "https://x/y.7z"}], sources)


def test_stackexchange_marker_with_other_settings_stops_the_run(tmp_path):
    import json
    import py7zr
    import pytest
    url = "https://archive.org/download/stackexchange/cs.stackexchange.com.7z"
    dest = tmp_path / "cs_stackexchange"
    dest.mkdir()
    (tmp_path / "Posts.xml").write_text(POSTS, encoding="utf-8")
    with py7zr.SevenZipFile(dest / download.safe_name(url, ".7z"), "w") as z:
        z.write(tmp_path / "Posts.xml", "Posts.xml")
    (dest / download.SE_MARKER).write_text(json.dumps(
        {"archive": url, "sha256": "", "settings": {**SE_CFG, "min_answer_score": 1}, "question_ids": [1]}),
        encoding="utf-8")
    row = {"source_name": "cs_stackexchange", "url_or_title": url}
    with pytest.raises(SystemExit, match="ayarlar"):
        download.download_stackexchange_source(row, tmp_path, None, None, {"stackexchange": SE_CFG}, [None])
    assert not (dest / "threads").exists()


def test_select_files_skips_excluded_patterns(tmp_path):
    for rel in ["hashing/md5.cpp", "hashing/chaining.cpp", "graph/dinic.cpp", "graph/bfs.cpp"]:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text("int main() {}", encoding="utf-8")
    rows = [{"include_glob": "hashing/*.cpp", "max_files": "999"}, {"include_glob": "graph/*.cpp", "max_files": "999"}]
    chosen = download.select_files(tmp_path, rows, 42, exclude=["hashing/md5.cpp", "graph/dinic*"])
    assert chosen == {"hashing/*.cpp": ["hashing/chaining.cpp"], "graph/*.cpp": ["graph/bfs.cpp"]}
    assert download.select_files(tmp_path, rows, 42)["hashing/*.cpp"] == ["hashing/chaining.cpp", "hashing/md5.cpp"]



def test_se_license_follows_post_dates():
    old = {"date": "2015-03-01T10:00:00", "answers": [{"date": "2016-01-01T00:00:00"}]}
    mixed = {"date": "2017-12-01T10:00:00", "answers": [{"date": "2018-05-02T00:00:01"}]}
    new = {"date": "2019-01-01T10:00:00", "answers": []}
    assert download.se_license(old) == "CC BY-SA 3.0"
    assert download.se_license(mixed) == "CC BY-SA 3.0 + CC BY-SA 4.0"
    assert download.se_license(new) == "CC BY-SA 4.0"
