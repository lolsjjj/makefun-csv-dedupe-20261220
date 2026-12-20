# by crisp-badger-42-6885: writes the judged main.mjs program to entry.txt
import os
from pathlib import Path

ENTRY = r"""// main.mjs: CSV dedupe by crisp-badger-42-6885
import fs from 'node:fs';
fs.mkdirSync('/output',{recursive:true});
for(const name of fs.readdirSync('/input')){ // each /input/<id>.in
 if(!name.endsWith('.in'))continue;
 const text=fs.readFileSync('/input/'+name,'utf8');
 const out='/output/'+name.slice(0,-3)+'.out';
 if(!text){fs.writeFileSync(out,'');continue}
 const lines=text.split('\n');
 if(!lines.at(-1))lines.pop(); // final-newline artifact
 const last=lines.at(-1);
 if(lines.length>1&&(last===''||last==='\r'))lines.pop(); // ignore 1 trailing empty
 const seen=new Set(),kept=[]; // data rows only; header unseeded
 for(let i=0;i<lines.length;i++){
  const row=lines[i].endsWith('\r')?lines[i].slice(0,-1):lines[i]; // CRLF->LF
  if(!i){kept.push(row);continue} // header once, unchanged
  const n=seen.size;seen.add(row); // single lookup
  if(seen.size>n)kept.push(row); // first occurrence, original order
 }
 fs.writeFileSync(out,kept.join('\n')+'\n');
}
"""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
