from pathlib import Path
import re

index_path = Path("index.html")
papers_path = Path("papers.js")

idx = index_path.read_text(encoding="utf-8", errors="replace")

# 1. FAQ / Help text
idx = re.sub(
    r'\(DDCET,\s*GUJCET,\s*SSC,\s*RRB\)',
    '(DDCET)',
    idx
)

# 2. Assistant system prompt
idx = re.sub(
    r'Indian competitive/engineering exams \([^)]*\)',
    'DDCET (Diploma to Degree Common Entrance Test)',
    idx
)

# 3. Exam mapping entries (keep only DDCET)
idx = re.sub(
    r'^\s*\{\s*cat:\s*"(?:GUJCET|SSC|RRB|JEE|NEET|GATE)",\s*exam:\s*"[^"]*"\s*\},?\s*\n',
    '',
    idx,
    flags=re.MULTILINE
)

# 4. Placeholder in admin form
idx = idx.replace(
    'e.g. DDCET Full Mock 3 or RRB NTPC Mock 1',
    'e.g. DDCET Full Mock 3'
)

index_path.write_text(idx, encoding="utf-8")

# 5. Comment out non-DDCET blocks in papers.js (safe, reversible)
papers = papers_path.read_text(encoding="utf-8", errors="replace")
lines = papers.splitlines(keepends=True)
out = []
skip_block = False
brace_depth = 0

for line in lines:
    if not skip_block and re.search(r'category:\s*"(GUJCET|SSC|RRB|JEE|NEET|GATE)"', line):
        # Backtrack to opening '{' if in current object
        buf = []
        while out and '{' not in out[-1]:
            buf.append(out.pop())
        if out and '{' in out[-1]:
            obj_start = out.pop()
            skip_block = True
            brace_depth = obj_start.count('{') - obj_start.count('}') + line.count('{') - line.count('}')
            out.append('/* DDCET-ONLY: ' + obj_start.rstrip('\r\n') + '\n')
            out.append('   ' + line.rstrip('\r\n') + '\n')
            for b in reversed(buf):
                brace_depth += b.count('{') - b.count('}')
                out.append('   ' + b.rstrip('\r\n') + '\n')
            continue
    if skip_block:
        brace_depth += line.count('{') - line.count('}')
        out.append('   ' + line.rstrip('\r\n') + '\n')
        if brace_depth <= 0:
            out.append('*/\n')
            skip_block = False
        continue
    out.append(line)

papers_path.write_text(''.join(out), encoding="utf-8")
print("Patched index.html and papers.js")
