"""Reconstruct the original pilot prompts from the fixed pre-answer plan and v0.3.0 skills."""
import argparse
import hashlib
import json
from pathlib import Path
P = Path(__file__).resolve().parent
K = P.parent.parent
GENERIC = "Take the time needed to understand the request. Read the supplied information carefully and keep the user’s actual goal in mind. Plan an approach before writing when it helps. Pay attention to details, avoid avoidable mistakes, and review your answer before responding. Follow the requested format and keep the response useful and clear. Check that the conclusion follows from the information provided. Be accurate and honest when information is incomplete. If something is straightforward, answer simply. Do not claim to have performed actions or checks that you did not perform. Use your judgment to give the best answer you can. "
BASE = "You are answering a set of fictional, unrelated tasks. Treat each task independently. Answer the tasks in order. Produce only a JSON object mapping task IDs to your final answer strings, without extra commentary. Do not use any tools, external information or other files to solve the tasks. Tool use is restricted to reading THIS input file and writing the requested output file. Do not include private reasoning. Respect each answer's requested format and length. For tasks requesting JSON, encode your final JSON as a string in the outer object."
def generate(out):
    plan=json.loads((P/'preregistration.json').read_text())
    out.mkdir(parents=True,exist_ok=True)
    for arm,code in plan['arms'].items():
        sections=[BASE]
        for c in plan['cases']:
            skill=(K/'skills'/c['skill']/'SKILL.md').read_text()
            if arm=='skill': instruction=skill
            elif arm=='generic':
                count=len(skill.split());words=GENERIC.split();instruction=' '.join((words*((count+len(words)-1)//len(words)))[:count])
            else: instruction=None
            sections.append(f"\nTASK {c['id']}\n"+(f"Optional task guidance:\n{instruction}\n" if instruction else "")+f"User request:\n{c['prompt']}\n")
        dest=out/f'{code}_input.txt';dest.write_text('\n'.join(sections))
        print(dest.name,hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('out',type=Path);generate(parser.parse_args().out)
