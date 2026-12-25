"""07_token_count testleri: JSONL güncellemesi metni ve satır yapısını bozmaz."""
import importlib
import json

t = importlib.import_module("scripts.07_token_count")


def test_update_jsonl_keeps_unicode_line_separators_inside_text(tmp_path):
    records = [{"document_id": "DOC_000001", "text": "a\u2028b\x85c\x0bd", "token_count": None},
               {"document_id": "DOC_000002", "text": "e\nf", "token_count": None}]
    path = tmp_path / "train.jsonl"
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
                    encoding="utf-8", newline="\n")
    assert t.update_jsonl(path, {"DOC_000001": 3, "DOC_000002": 2}) == 2
    back = [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line]
    assert [r["text"] for r in back] == [r["text"] for r in records]
    assert [r["token_count"] for r in back] == [3, 2]
