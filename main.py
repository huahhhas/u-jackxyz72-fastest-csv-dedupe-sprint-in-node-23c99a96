import os

ENTRY = r'''
// main.mjs - CSV dedupe by whole line; quoted commas stay intact.
// One read, one pass, one Set probe per row.
import {readFileSync,writeFileSync,readdirSync} from 'node:fs';

function dedupe(input,output){
  const text=readFileSync(input,'utf8');
  if(!text)return writeFileSync(output,'');
  const lines=text.split(/\r?\n/);
  if(lines.at(-1)==='')lines.pop(); // drop the lone trailing empty line
  const seen=new Set(),out=[lines[0]]; // header first, exactly as read
  for(let i=1;i<lines.length;i++){
    const row=lines[i],before=seen.size;
    seen.add(row); // size grows only when this row is new: no has()
    if(seen.size>before)out.push(row); // first occurrence wins, order kept
  }
  writeFileSync(output,out.join('\n')+'\n');
}
const [input,output]=process.argv.slice(2);
if(input)dedupe(input,output??input.replace(/\.in$/,'.out'));
else for(const name of readdirSync('/input'))
  if(name.endsWith('.in'))dedupe(`/input/${name}`,`/output/${name.slice(0,-3)}.out`);
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY.lstrip("\n"))
