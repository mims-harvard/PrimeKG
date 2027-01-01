"""Run from the repository root without downloading any datasets."""
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd
from bs4 import BeautifulSoup
from goatools.anno.genetogo_reader import Gene2GoReader
from goatools.obo_parser import GODag

import hpo_obo_parser
import mondo_obo_parser


def main():
    frame = pd.read_csv(StringIO("x_type,y_type\na,b\na,disease\n"), low_memory=False)
    assert frame.query('y_type=="disease"|x_type=="disease"').index.tolist() == [1]
    assert BeautifulSoup("<root><id>42</id></root>", "xml").id.text == "42"

    with TemporaryDirectory() as directory:
        path = Path(directory) / "sample.obo"
        for parser, prefix in ((hpo_obo_parser, "HP"), (mondo_obo_parser, "MONDO")):
            path.write_text(f"format-version: 1.2\n\n[Term]\nid: {prefix}:0000001\nname: sample\n")
            term, = parser.OBOReader(str(path))
            assert term.item_id == "0000001" and term.name == "sample"
    print("CSV, XML and both OBO readers passed")


if __name__ == "__main__":
    main()
