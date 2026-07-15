import json,os,subprocess,sys,tempfile,unittest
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
 def test_control_unknown_argument_is_safe(self):
  env=os.environ|{"PYTHONPATH":str(Path(__file__).resolve().parents[1]/"src")}
  r=subprocess.run([sys.executable,"-m","repo_hygiene_report.cli","--unknown","\x1b]52;c;x\x07"],text=True,capture_output=True,env=env)
  self.assertEqual(2,r.returncode);self.assertNotIn("\x1b",r.stderr)
if __name__=="__main__":unittest.main()
