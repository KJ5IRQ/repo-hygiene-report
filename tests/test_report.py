import json,tempfile,unittest
from pathlib import Path
from repo_hygiene_report.cli import findings,main
class Tests(unittest.TestCase):
 def test_gaps_and_clean(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d); self.assertEqual(5,len(findings(p)))
   for n in ("README.md","LICENSE",".gitignore","pyproject.toml",".github/workflows/test.yml"):
    q=p/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_text("")
   self.assertEqual([],findings(p));self.assertEqual(0,main(["--format","json",str(p)]))
 def test_invalid_root(self): self.assertEqual(2,main(["/definitely/missing"]))
if __name__=="__main__":unittest.main()
