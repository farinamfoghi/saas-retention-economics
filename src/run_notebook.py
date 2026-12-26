"""Execute the decision notebook from a fresh kernel and save a separate file."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path(__file__).resolve().parents[1]
source=root/'notebooks/01_decision_analysis.ipynb'
nb=nbformat.read(source,as_version=4)
NotebookClient(nb,kernel_name='python3',timeout=180,resources={'metadata':{'path':str(root)}}).execute()
out=source.with_name('01_decision_analysis.executed.ipynb')
nbformat.write(nb,out)
print(out)
