from __future__ import annotations
import argparse,json
from pathlib import Path

REQUIRED=("README.md","LICENSE",".gitignore","pyproject.toml",".github/workflows/test.yml")
class SafeParser(argparse.ArgumentParser):
 def error(self,message): super().error(json.dumps(message,ensure_ascii=True))
def findings(root: str|Path)->list[dict[str,str]]:
 p=Path(root)
 if not p.is_dir(): raise ValueError("repository root is not a directory")
 return [{"code":"missing-file","path":name,"message":f"missing {name}"} for name in REQUIRED if not (p/name).is_file()]
def main(argv=None)->int:
 p=SafeParser(prog="repo-hygiene-report");p.add_argument("root",nargs="?",default=".");p.add_argument("--format",choices=("text","json"),default="text");a=p.parse_args(argv)
 try: items=findings(a.root)
 except ValueError as e: print(f"repo-hygiene-report: {json.dumps(str(e))}");return 2
 if a.format=="json": print(json.dumps({"findings":items,"schema_version":1},sort_keys=True))
 else:
  for item in items: print(f"{json.dumps(item['path'])}: {item['code']}: {json.dumps(item['message'])}")
 return 1 if items else 0
if __name__=="__main__": raise SystemExit(main())
