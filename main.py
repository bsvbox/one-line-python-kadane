"""Write the chosen one-liner to /output/entry.txt (program/v1).

The entry is Kadane's algorithm as a single line: the largest sum of any
contiguous subarray, computed in one pass with the walrus operator.
"""
import os

LINE = "print(max((lambda s=0:[(s:=max(x,s+x))for x in[-2,1,-3,4,-1,2,1,-5,4]])()))  # Kadane: max subarray sum"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

# Self-check before writing: exactly one line, inside the 1-500 char gate,
# and valid Python that runs as written.
assert LINE.count("\n") == 0 and 1 <= len(LINE) <= 500
compile(LINE, "<entry>", "exec")

path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)

# Read back and verify what landed on disk matches the line exactly.
with open(path, encoding="utf-8") as f:
    assert f.read() == LINE
print(f"wrote {len(LINE)} chars to {path}")
