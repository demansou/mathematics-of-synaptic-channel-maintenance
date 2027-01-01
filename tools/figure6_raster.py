"""Sert Figure 6: use NoFake to test actual PDF extraction, then calibrate
visually checked raster bar tops (NOT marker-level observations)."""
import argparse
import hashlib
import io
import json
import sys
from pathlib import Path

PDF_SHA = "b99fdc08557abca1f3e3ad091065149b31e3980bae55a047a92cac9610696df7"
PAGE_INDEX = 27
# Coordinates in native embedded 952x867 pixel image; visually picked bar
# outlines, no inferred raw values. Axis y0 at value 0, y1 at value 1.
PANELS = {
    "6C_Nav1.4": {"y0":380.8,"y1":252.5,"box":[770,208,949,414],
                  "tops":[315,331,303.5,313.5,293,335]},
    "6F_AnkG": {"y0":833.5,"y1":697,"box":[770,653,951,866],
                  "tops":[792,797,766.5,762,750.5,796]},
}
# Deliberately conservative coordinate sensitivity, not a confidence interval.
ERR = 3.0

def calibrate(y, y0,y1):
    return (y0-y)/(y0-y1)

def bounds(y,y0,y1,e=ERR):
    import itertools
    vals=[calibrate(y+d,y0+d0,y1+d1)
          for d,d0,d1 in itertools.product((-e,e),repeat=3)]
    return [min(vals),max(vals)]

def read_means():
    out={}
    for label,p in PANELS.items():
        rows=[]
        for age in (1,2,6):
            k=(1,2,6).index(age)*2
            control,cko=p["tops"][k:k+2]
            cv,kv=(calibrate(y,p["y0"],p["y1"]) for y in (control,cko))
            ci,ki=(bounds(y,p["y0"],p["y1"]) for y in (control,cko))
            rows.append(dict(age_months=age,control=round(cv,6),cko=round(kv,6),
                control_coordinate_bounds=[round(x,6) for x in ci],
                cko_coordinate_bounds=[round(x,6) for x in ki],
                cko_minus_control=round(kv-cv,6)))
        out[label]=dict(p,manual_bar_estimates=rows)
    return out

def run(pdf,nofake):
    b=pdf.read_bytes()
    if hashlib.sha256(b).hexdigest()!=PDF_SHA:
        raise ValueError("Source PDF edition/hash differs; recalibrate before use")
    sys.path.insert(0,str(nofake/"调查流程"/"数值核查"))
    import numpy as np
    from PIL import Image
    import pymupdf
    from rng_ref.sources import pdf_vector,raster
    with pymupdf.open(pdf) as doc:
        page=doc[PAGE_INDEX]
        imgs=page.get_images(full=True)
        if len(imgs)!=1 or tuple(imgs[0][2:4])!=(952,867):
            raise ValueError("Expected one 952x867 embedded raster")
        image=np.array(Image.open(io.BytesIO(doc.extract_image(imgs[0][0])["image"])).convert("RGB"))
        vector_count=len(pdf_vector.families_on_page(page))
    report=read_means()
    for label,p in report.items():
        x0,y0,x1,y1=p["box"]
        sequences=raster.extract_array(image[y0:y1,x0:x1],"pdf_image",str(pdf),"page 28 "+label)
        p["nofake_candidate_sequences"]=len(sequences)
    return dict(source="https://digitalcommons.library.tmc.edu/baylor_docs/7276/",
                source_pdf_sha256=PDF_SHA, pdf_page=PAGE_INDEX+1, printed_page=27,
                inventory=pdf_vector.inventory(pdf),page_vector_families=vector_count,
                pixel_sensitivity=ERR,panels=report,
                status="approximate visually calibrated bar heights; no independent raw data or p-value recomputation")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf",type=Path)
    ap.add_argument("--nofake",type=Path,required=True)
    a=ap.parse_args()
    print(json.dumps(run(a.pdf,a.nofake),indent=2))
