#!/usr/bin/env python3
"""Reconstruct supplementary mammalian ortholog and mapped EXOC4 peptide references.
Run after build_ramachandran.py in the same directory. No human coverage substitution.
The exact chosen public entity and chain identifiers are fixed to make the supplement reproducible.
"""
import json,hashlib
from pathlib import Path
from build_ramachandran import get,jd,points,read_cif
refs=[
 ("DAB1","1NTV","1","A","P97318","Mus musculus",10090),
 ("CDH8","2A62","1","A","P97291","Mus musculus",10090),
 ("ATP2A1","4NAB","1","A","P04191","Oryctolagus cuniculus",9986),
 ("NPAS3","5SY7","2","B","Q9QZQ0","Mus musculus",10090),
 ("DDN","6J69","2","B","Q80TS7","Mus musculus",10090),
 ("PPFIA3","6KIP","2","B","P60469","Mus musculus",10090),
 ("SEMA6D","7Y4O","1","A","A0A0G2JZC4","Rattus norvegicus",10116),
 ("EXOC4","8AY2","1","A","Q62824","Rattus norvegicus",10116),
 ("EXOC4","7PC5","2","B","Q96A65","Homo sapiens",9606)]
p=Path("ramachandran-data.json"); data=json.loads(p.read_text())
for symbol,pid,entity,chain,accession,species,tax in refs:
 g=next(x for x in data["records"] if x["symbol"]==symbol)
 url=f"https://files.rcsb.org/download/{pid}.cif.gz"
 meta=f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pid}/{entity}"
 try:
  e=jd(meta); info=e["rcsb_polymer_entity_container_identifiers"]
  assert accession in info["uniprot_ids"] and chain in info["auth_asym_ids"]
  assert len(e["rcsb_entity_source_organism"])==1 and e["rcsb_entity_source_organism"][0]["ncbi_taxonomy_id"]==tax
  source=e["rcsb_entity_source_organism"][0]; assert symbol.lower() in [x["value"].lower() for x in source.get("rcsb_gene_name",[])] or (pid=="7PC5" and accession=="Q96A65")
  rseq=next(x for x in info["reference_sequence_identifiers"] if x["database_accession"]==accession)
  entry=jd(f"https://data.rcsb.org/rest/v1/core/entry/{pid}");raw=get(url);out,n,nc=points(read_cif(raw,chain))
  if len(out)<5:raise ValueError(f"only {len(out)} complete torsions")
  res=entry.get("rcsb_entry_info",{}).get("resolution_combined",[])
  model={"kind":"Experimental human peptide" if tax==9606 else "Experimental ortholog context","id":pid,"chain":chain,"referenceAccession":accession,"species":species,"taxId":tax,"coverage":rseq.get("reference_sequence_coverage"),"method":entry["exptl"][0]["method"],"resolution":res[0] if res else None,"url":url,"mapping":meta,"sha256":hashlib.sha256(raw).hexdigest(),"observed":n,"completeBackbone":nc,"points":out}
  if not any(m["id"]==pid for m in g["models"]):g["models"].append(model)
  g["status"]="Human synthetic peptide only + ortholog context" if tax==9606 else "Ortholog context available; no verified human coordinate points"
  print(symbol,pid,species,len(out),model["coverage"])
 except Exception as e:
  g["notes"].append(f"Supplemental {pid}: {str(e)[:120]}")
  print(symbol,pid,"SKIPPED",str(e)[:120])
p.write_text(json.dumps(data,separators=(",",":")))
