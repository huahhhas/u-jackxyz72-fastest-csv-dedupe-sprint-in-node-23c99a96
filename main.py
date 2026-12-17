import os

ENTRY = r'''
// main.mjs - dedupe CSV by whole line; quoted commas need no parsing.
// One read, one pass, one Set lookup per row.
import {readFileSync,writeFileSync,readdirSync} from 'node:fs';

function dedupe(input,output){
  const text=readFileSync(input,'utf8');
  if(!text)return writeFileSync(output,'');
  const lines=text.split(/\r?\n/);
  if(lines.at(-1)==='')lines.pop(); // ignore single trailing empty line
  const seen=new Set(),kept=[lines[0]]; // header once, unchanged
  for(let i=1;i<lines.length;i++){
    const row=lines[i],size=seen.size;
    seen.add(row); // size grows only on first occurrence: no has() lookup
    if(seen.size>size)kept.push(row); // drop exact dupes, keep order
  }
  writeFileSync(output,kept.join('\n')+'\n');
}
const [input,output]=process.argv.slice(2);
if(input)dedupe(input,output??input.replace(/\.in$/,'.out'));
else for(const name of readdirSync('/input'))
  if(name.endsWith('.in'))dedupe(`/input/${name}`,`/output/${name.slice(0,-3)}.out`);
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY.lstrip("\n"))
