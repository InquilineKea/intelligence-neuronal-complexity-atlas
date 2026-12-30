#!/usr/bin/env python3
"""Canonical URL/title migration of the public atlas, preserving all measured data.
Run only in the newly imported repository. Idempotent; no file deletions.
"""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
OLD="genes-encoding-brain-proteins"
NEW="intelligence-neuronal-complexity-atlas"
BASE="https://inquilinekea.github.io/"+NEW+"/"
NAME="Genetics of Intelligence and Neuronal Complexity"
types={".html",".json",".js",".mjs",".cjs",".md",".xml",".py",".css",".txt"}
changed=[]
for p in sorted(ROOT.rglob("*")):
    rel=p.relative_to(ROOT)
    if p==Path(__file__).resolve() or not p.is_file() or p.suffix not in types or any(q in {".git",".github","node_modules","_site","scripts"} for q in rel.parts): continue
    try: src=p.read_text(encoding="utf-8")
    except UnicodeDecodeError: continue
    t=src
    # Keep the already published, valid cover-image asset name unchanged.
    t=re.sub(r"(?i)(https?://inquilinekea\.github\.io/)"+OLD+r"(?=/|[?#\"'<>\s]|$)",lambda m:m.group(1)+NEW,t)
    t=re.sub(r"(?i)(https?://github\.com/inquilinekea/)"+OLD+r"(?=/|[?#\"'<>\s]|$)",lambda m:m.group(1)+NEW,t)
    t=t.replace("/"+OLD+"/","/"+NEW+"/")
    t=t.replace('var HERE = "'+OLD+'";','var HERE = "'+NEW+'";')
    t=t.replace("Genes Encoding Brain Proteins · Intelligence & Dendritic Complexity",NAME)
    t=t.replace("Genes Encoding Brain Proteins — Intelligence and Dendritic Complexity",NAME+" — Human cortical neurons, physiology and molecular biology")
    t=t.replace("Human Cortical Neurons &amp; Intelligence — Structure, Physiology &amp; Molecular Genetics",NAME+" — Human cortical neurons, physiology and molecular biology")
    t=t.replace("Human Cortical Neurons & Intelligence — Structure, Physiology & Molecular Genetics",NAME+" — Human cortical neurons, physiology and molecular biology")
    t=t.replace("Human Cortical Neurons &amp; Intelligence",NAME)
    t=t.replace("Human Cortical Neurons & Intelligence",NAME)
    t=t.replace("Genes Encoding Brain Proteins",NAME)
    t=t.replace("Brain Protein Atlas","Intelligence and Neuronal Complexity Atlas")
    t=t.replace("Human Cortical Neurons<br>&amp; Intelligence","Genetics of Intelligence<br>&amp; Neuronal Complexity")
    if t!=src:
        p.write_text(t,encoding="utf-8")
        changed.append(str(rel))
assert (ROOT/"index.html").exists()
assert NAME in (ROOT/"index.html").read_text()
assert BASE in (ROOT/"index.html").read_text()
assert len(list((ROOT/"genes").rglob("*.html")))>=1000
sitemap=(ROOT/"sitemap.xml").read_text()
assert "inquilinekea.github.io/"+OLD not in sitemap
for p in [ROOT/"index.html",*list((ROOT/"genes").rglob("*.html"))[:8],*list((ROOT/"records").rglob("*.html"))[:8]]:
    assert "inquilinekea.github.io/"+OLD not in p.read_text(),p
for p in [ROOT/"research-guide.html",ROOT/"genes/grm3.html",ROOT/"records/cpx-1004.html"]:
    assert "github.com/InquilineKea/"+OLD not in p.read_text(),p
print(f"Updated {len(changed)} files; all original scientific records retained.")
