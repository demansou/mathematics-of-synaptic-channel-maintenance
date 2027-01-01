#!/usr/bin/env python3
"""Audit only source-reported design metadata; no figure digitization implied."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10942750.319/PMC10942750.319.xml"
SHA256 = "3aabb20d26a43c406a2972066e77d43e4fe19a361729fd8515e185e9c21c3b0c"
DOI = "10.1113/JP285894"

# Manually specified mappings checked against exact strings in the publisher manuscript.
# N refers to reported animal counts; n refers to nested measurements, not independent animals.
DESIGNS = [
    ("F2", "G,H", "3 mice/genotype at each time point; n=15-20 NMJs/mouse", 3, 15, 20),
    ("F2", "I", "3 mice/genotype at each time point; n=20 NMJs/mouse", 3, 20, 20),
    ("F4", "H", "3 mice/age; n=15-20 NMJs/mouse", 3, 15, 20),
    ("F4", "I-K", "3 mice/genotype at each time point; n=10-15 NMJs/mouse", 3, 10, 15),
    ("F5", "I-K", "3 mice/genotype at each time point; n=10-20 NMJs/mouse", 3, 10, 20),
]
FATIGUE = [("F2", "L"), ("F4", "N"), ("F5", "N"), ("F7", "L")]

def clean(node):
    return " ".join("".join(node.itertext()).split())

def audit(path):
    contents = Path(path).read_bytes()
    digest = hashlib.sha256(contents).hexdigest()
    if digest != SHA256:
        raise ValueError(f"Unexpected source digest: {digest}; expected {SHA256}")
    root = ET.fromstring(contents)
    if DOI not in [clean(i) for i in root.findall(".//article-id")]:
        raise ValueError("Article DOI does not match")
    captions = {f.get("id"): clean(f.find("caption")) for f in root.findall(".//fig")}
    design_rows = []
    for f, panel, statement, n_animals, low, high in DESIGNS:
        if statement not in captions[f]:
            raise ValueError(f"Design evidence not found: {f} {panel}")
        design_rows.append(dict(figure=f, panels=panel, animal_count_as_reported=n_animals,
            nested_nmjs_per_mouse=[low, high], conditional_total_nmjs=[n_animals*low, n_animals*high],
            note="Count arithmetic conditional on 3 mice in the relevant comparison cell; not verified plotted point count."))
    if "N=2-4 mice/age" not in captions["F6"]:
        raise ValueError("F6 sample-size evidence missing")
    if "N=3 mice/age" not in captions["F7"]:
        raise ValueError("F7 sample-size evidence missing")
    fatigue = []
    for f,panel in FATIGUE:
        m=re.search(r"interaction p=(\d+\.\d+)",captions[f])
        if not m:
            raise ValueError(f"No reported interaction p value: {f}")
        fatigue.append(dict(figure=f, panel=panel, reported_interaction_p=float(m.group(1)), status="transcribed, not recomputed"))
    label_flag = "β1 spectrin" in captions["F5"] and "Red = β2 cKO mice." in captions["F5"]
    if not label_flag:
        raise ValueError("Expected F5 genotype-label mismatch not found")
    return dict(source=SOURCE, source_sha256=digest, doi=DOI,
                status="caption_metadata_verified; plotted data and ANOVA not reconstructed",
                design_rows=design_rows, central_panels=[
                    dict(figure="F6",panels="C,F",animals_as_reported="2-4 mice/age",
                         nested_n_per_mouse=None, normalization="Nav1.4 or AnkG / alpha-BTX mean intensity",error_bars="SD"),
                    dict(figure="F7",panels="G,H,I",animals_as_reported="3 mice/age",
                         nested_n_per_mouse=None,error_bars="SD")],
                fatigue= fatigue, caption_flag="F5 caption's final red genotype label is beta2 cKO although title/text describe beta1 cKO. Query authors only if pursuing original analysis; not misconduct evidence.")
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml",type=Path)
    args=parser.parse_args()
    print(json.dumps(audit(args.xml),indent=2))
