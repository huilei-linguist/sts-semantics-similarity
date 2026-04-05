import nbformat as nbf
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Usage: python clean_notebook.py <notebook.ipynb>")
    sys.exit(1)

input_path = Path(sys.argv[1])
output_path = input_path.with_suffix(".clean.ipynb")

nb = nbf.read(input_path, as_version=4)

# Remove widget metadata if present
nb.metadata.pop("widgets", None)

# Optional but very safe: remove execution metadata
for cell in nb.cells:
    cell.metadata.pop("execution", None)

nbf.write(nb, output_path)
print(f"✔ Cleaned notebook written to {output_path}")

