"""Toy comparison on hand-made scenarios: how often is outdated info returned?"""
import tempfile
from pathlib import Path
from codemem import Memory

def run(plain):
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        m = Memory(d, ":memory:")
        # 1: a decision is replaced
        m.add({"kind": "decision", "topic": "database", "text": "database is MongoDB"})
        m.add({"kind": "decision", "topic": "database", "text": "we moved to Postgres database"})
        bad += any("MongoDB" in r["text"] for r in m.search("which database", plain=plain))
        # 2: the referenced file changes
        f = Path(d, "auth.py"); f.write_text("def login(): pass")
        m.add({"kind": "fact", "file": "auth.py", "text": "auth login lives in auth.py"})
        f.write_text("# moved to middleware.py")
        bad += any("auth.py" in r["text"] for r in m.search("where is auth login", plain=plain))
        # 3: an old task note expires
        m.add({"kind": "task", "text": "currently fixing checkout timeout"}, now=1)
        bad += any("checkout" in r["text"] for r in m.search("checkout task", plain=plain))
        m.db.close()
    return bad

if __name__ == "__main__":
    print(f"plain retrieval: {run(True)}/3 queries returned outdated info")
    print(f"codemem:         {run(False)}/3 queries returned outdated info")
