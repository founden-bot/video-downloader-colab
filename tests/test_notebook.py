"""Runs the notebook's cells as they stand, in a kernel of their own: python -m pytest"""

import json
import os
import re
import subprocess
import sys

import nbformat
from nbclient import NotebookClient

HERE = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK = os.path.join(os.path.dirname(HERE), "video_downloader.ipynb")


def test_the_notebook_is_what_build_writes():
    with open(NOTEBOOK, encoding="utf-8") as file:
        before = file.read()
    subprocess.run([sys.executable, os.path.join(HERE, "build.py")], check=True)
    with open(NOTEBOOK, encoding="utf-8") as file:
        assert file.read() == before
    nbformat.validate(nbformat.read(NOTEBOOK, 4))


def test_it_downloads_and_packs(tmp_path, monkeypatch):
    """With a key when SUPRSONIC_API_KEY is set, which is typed into the second cell as a person would."""
    key = os.environ.get("SUPRSONIC_API_KEY", "")
    monkeypatch.delenv("SUPRSONIC_API_KEY", raising=False)
    book = nbformat.read(NOTEBOOK, 4)
    first, second, third = (cell for cell in book.cells if cell.cell_type == "code")
    first.source = re.sub(r'^links = ".*?"', f'links = "{os.environ.get("LINKS", "https://www.youtube.com/watch?v=jNQXAC9IVRw")}"',
                          first.source, flags=re.M).replace('quality = "1080"', 'quality = "360"')
    monkeypatch.setenv("TYPED", key)
    second.source = second.source.replace("from getpass import getpass", "getpass = lambda words: os.environ['TYPED']")
    if not key:
        book.cells.remove(second)
    NotebookClient(book, timeout=600, resources={"metadata": {"path": str(tmp_path)}}).execute()
    said = ["".join(str(part.get("text", "")) for part in cell.get("outputs", [])) for cell in book.cells if cell.cell_type == "code"]
    print(json.dumps(said, indent=1))
    assert key not in "".join(said) or not key
    assert "video_downloader" not in said[-1] and os.path.exists(tmp_path / "videos.zip")
    assert "report.csv" in os.listdir(tmp_path / "videos") and len(os.listdir(tmp_path / "videos")) > 1


def test_run_all_asks_for_a_key_only_when_something_is_missing(tmp_path):
    book = nbformat.read(NOTEBOOK, 4)
    first, second, _ = (cell for cell in book.cells if cell.cell_type == "code")
    asked = "getpass = lambda words: print('ASKED') or ''"
    for missing, said in ((False, "no key is needed"), (True, "ASKED")):
        second.source = second.source.replace("from getpass import getpass", asked)
        first.source = f"import os\nmissing = {missing}\ndef download(): raise SystemExit('asked again without a key')"
        book.cells = [first, second]
        NotebookClient(book, timeout=60, resources={"metadata": {"path": str(tmp_path)}}).execute()
        assert said in second.outputs[0]["text"]
