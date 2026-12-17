import json
import os
import sys

import nibabel as nib
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from wma.io import save_tcks


def fibers(n):
    return [np.array([[0.0, 1.0], [0.0, 1.0], [0.0, 1.0]]) for _ in range(n)]


def test_writes_bundles_and_index(tmp_path):
    out = tmp_path / "tracts_tck"
    save_tcks([{"name": "Arc_L", "fibers": fibers(3)}, {"name": "Empty", "fibers": []},
               {"name": "CST_R", "fibers": fibers(2)}], str(out))
    index = json.loads((out / "tcks.json").read_text())
    assert index == [{"name": "Arc_L", "filename": "Arc_L.tck", "nfibers": 3},
                     {"name": "CST_R", "filename": "CST_R.tck", "nfibers": 2}]
    assert sorted(os.listdir(out / "tcks")) == ["Arc_L.tck", "CST_R.tck"]
    for entry in index:
        assert len(nib.streamlines.load(str(out / "tcks" / entry["filename"])).streamlines) == entry["nfibers"]


def test_no_tracts_writes_no_index(tmp_path):
    save_tcks([{"name": "Empty", "fibers": []}], str(tmp_path))
    assert not (tmp_path / "tcks.json").exists()
