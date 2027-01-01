#!/usr/bin/env python3
"""Public coordinate-only atlas. Python stdlib and curl; no modeling/MD.
Usage: python3 build_ramachandran.py source.json output.json
source.json is the source project's public data.json. Local HTTP cache optional.
"""
import csv, gzip, hashlib, json, math, os, re, subprocess, sys, concurrent.futures
from pathlib import Path
ROOT=Path(".rama-cache"); ROOT.mkdir(exist_ok=True)
SOURCE=sys.argv[1] if len(sys.argv)>1 else "source.json"
OUTPUT=sys.argv[2] if len(sys.argv)>2 else "ramachandran-data.json"
DATA=json.load(open(SOURCE))
STRUCT=[
("COL1A1","P02452","Type I collagen","Tendon collagen matrix","29570396"),
("COL1A2","P08123","Type I collagen","Tendon collagen matrix","29570396"),
("COL2A1","P02458","Type II collagen","Articular cartilage matrix","27384346"),
("COL3A1","P02461","Type III collagen","Fibrillar matrix comparator; individual isoform half-life not established","29570396"),
("COL4A1","P02462","Type IV collagen","Basement-membrane network comparator; not quantified by tendon studies","27384346"),
("COL4A2","P08572","Type IV collagen","Basement-membrane network comparator; not quantified by tendon studies","27384346"),
("COL5A1","P20908","Type V collagen","Fibrillar collagen comparator; individual isoform half-life not established","29570396"),
("ELN","P15502","Elastin","Human lung elastic fibers, radiocarbon mean carbon residence 74 years","2022748"),
("CRYAA","P02489","Alpha-A crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYAB","P02511","Alpha-B crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYBA1","P05813","Beta-A1 crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYBA4","P53673","Beta-A4 crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYBB1","P53674","Beta-B1 crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYBB2","P43320","Beta-B2 crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYBB3","P26998","Beta-B3 crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYGC","P07315","Gamma-C crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYGD","P07320","Gamma-D crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("CRYGS","P22914","Gamma-S crystallin","Human lens nucleus, class-level radiocarbon","18231610"),
("ACAN","P16112","Aggrecan","Cartilage proteoglycan comparator; collagen turnover does not establish aggrecan turnover","27384346"),
("FBN1","P35555","Fibrillin 1","Elastic-fiber microfibril comparator; elastin turnover does not establish fibrillin turnover","2022748")]
def get(url):
 p=ROOT/(hashlib.sha256(url.encode()).hexdigest()+".raw")
 if p.exists():return p.read_bytes()
 b=subprocess.run(["curl","-fLsS","--connect-timeout","10","--max-time","35","--max-filesize","35000000",url],capture_output=True)
 if b.returncode: raise IOError(f"curl {b.returncode}: "+b.stderr.decode(errors="replace")[:150])
 p.write_bytes(b.stdout)
 return b.stdout
def jd(url):return json.loads(get(url))
def norm(v):return math.sqrt(sum(x*x for x in v))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def scale(a,b):return tuple(x*b for x in a)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def torsion(a,b,c,d):
 b0=sub(a,b); b1=sub(c,b); b2=sub(d,c)
 n=norm(b1)
 if n<1e-9:return None
 b1=scale(b1,1/n);v=sub(b0,scale(b1,dot(b0,b1)));w=sub(b2,scale(b1,dot(b2,b1)))
 if norm(v)<1e-9 or norm(w)<1e-9:return None
 return math.degrees(math.atan2(dot(cross(b1,v),w),dot(v,w)))
def points(rows,isaf=False):
 # choose a coherent altloc within residue (blank shared, highest summed occupancy among complete conformers)
 rec={}
 for n,auth,aa,atom,alt,xyz,occ,b in rows:
  r=rec.setdefault(n,{"aa":aa,"auth":auth,"atoms":{}})
  r["atoms"].setdefault(alt,{})[atom]=(xyz,occ,b)
 complete={}
 for n,r in rec.items():
  common=r["atoms"].get(".",{});cands=list(r["atoms"]) or ["."]
  a=max(cands,key=lambda alt:(sum((common|r["atoms"][alt]).get(x,(None,0,0))[1] for x in ("N","CA","C")) if all(x in (common|r["atoms"][alt]) for x in ("N","CA","C")) else -1,alt in (".","A")))
  vals=common|r["atoms"][a]
  if all(x in vals for x in ["N","CA","C"]):complete[n]=(r,vals)
 out=[]
 for i,(r,a) in sorted(complete.items()):
  if i-1 not in complete or i+1 not in complete:continue
  prev,p=complete[i-1]; nxt,q=complete[i+1]
  N,CA,C=(a[k][0] for k in ("N","CA","C"))
  if not (.9<norm(sub(p["C"][0],N))<1.8 and .9<norm(sub(C,q["N"][0]))<1.8):continue
  if not (1.1<norm(sub(N,CA))<1.75 and 1.2<norm(sub(CA,C))<1.8):continue
  phi=torsion(p["C"][0],N,CA,C);psi=torsion(N,CA,C,q["N"][0]);omega=torsion(p["CA"][0],p["C"][0],N,CA)
  if phi is None or psi is None or omega is None:continue
  aa=r["aa"]; cls="Gly" if aa=="GLY" else "Pro" if aa=="PRO" else "Hyp" if aa=="HYP" else "pre-Pro" if nxt["aa"] in ("PRO","HYP") else "Other"
  out.append([i,r["auth"],aa,cls,round(phi,2),round(psi,2),round(omega,2),round(a["CA"][2],2) if isaf else None])
 return out,len(rec),len(complete)
def read_af(data):
 rows=[]
 for l in data.decode().splitlines():
  if l.startswith("ATOM  ") and l[12:16].strip() in ("N","CA","C"):
   try: rows.append((int(l[22:26]),l[22:27].strip(),l[17:20].strip(),l[12:16].strip(),l[16].strip() or ".",tuple(float(l[i:i+8]) for i in (30,38,46)),float(l[54:60]),float(l[60:66])))
   except ValueError:continue
 return rows
def read_cif(data,chain):
 s=gzip.decompress(data).decode(errors="replace").splitlines()
 cols=[];rows=[];active=False
 for l in s:
  if l.startswith("_atom_site."):
   cols.append(l.strip().split(".")[1]);active=True;continue
  if active and l.startswith("#"):break
  if not active:continue
  if not l.startswith(("ATOM ","HETATM ")):continue
  f=l.split()
  if len(f)!=len(cols):continue
  d=dict(zip(cols,f))
  if d["auth_asym_id"].strip("'\"")!=chain or d["pdbx_PDB_model_num"]!="1" or d["label_atom_id"].strip("'\"") not in ("N","CA","C") or d["label_seq_id"] in (".","?"):continue
  try:rows.append((int(d["label_seq_id"]),d["auth_seq_id"]+("" if d["pdbx_PDB_ins_code"] in (".","?") else d["pdbx_PDB_ins_code"]),d["label_comp_id"],d["label_atom_id"],d["label_alt_id"],tuple(float(d[x]) for x in ("Cartn_x","Cartn_y","Cartn_z")),float(d["occupancy"]),float(d["B_iso_or_equiv"])))
  except (ValueError,KeyError):continue
 return rows
def source_record(g):
 p=g.get("protein") or {}
 return {"symbol":g["symbol"],"currentSymbol":g.get("currentSymbol",g["symbol"]),"accession":p.get("accession"),"name":p.get("name") or g["symbol"],"group":"intelligence","evidence":[k for k in ("common2017","rare2026","morph2023") if g.get(k)]}
def calculate(g):
 acc=g.get("accession");g["models"]=[];g["notes"]=[]
 if not acc:g["status"]="No reviewed accession in source roster";return g
 # Experimental mapping explicitly from human UniProt accession; choose one human, preferably continuous coverage.
 try:
  req=f"https://www.ebi.ac.uk/pdbe/graph-api/mappings/best_structures/{acc}"
  rows=jd(req).get(acc,[])
  eligible=[r for r in rows if r.get("tax_id")==9606 and r.get("pdb_id") and r.get("chain_id")]
  # Prefer a useful domain/full-chain structure; coverage dominates; X-ray/cryoEM preferred over NMR at tie.
  eligible.sort(key=lambda r:(-float(r.get("coverage") or 0),0 if r.get("experimental_method") in ("X-ray diffraction","Electron microscopy") else 1,float(r.get("resolution") or 99)))
  for row in eligible[:3]:
   try:
    pid=row["pdb_id"].upper();chain=row["chain_id"]
    url=f"https://files.rcsb.org/download/{pid}.cif.gz";raw=get(url)
    out,n,nc=points(read_cif(raw,chain))
    if len(out)<5:raise ValueError("fewer than 5 valid torsions")
    g["models"].append({"kind":"Experimental PDB","id":pid,"chain":chain,"coverage":row.get("coverage"),"uniprotRange":[row.get("unp_start"),row.get("unp_end")],"method":row.get("experimental_method"),"resolution":row.get("resolution"),"url":url,"mapping":req,"sha256":hashlib.sha256(raw).hexdigest(),"observed":n,"completeBackbone":nc,"points":out})
    break
   except Exception as e:g["notes"].append(f"PDB {row['pdb_id']} chain {row['chain_id']}: {str(e)[:150]}")
 except Exception as e:g["notes"].append("PDB mapping: "+str(e)[:150])
 # AlphaFold reference if no PDB or selected experimental fragment (<80% mapped), plus collagen/elastin comparison.
 if not g["models"] or (g["models"][0].get("coverage") or 0)<.8 or g["symbol"].startswith("COL") or g["symbol"]=="ELN":
  try:
   api=f"https://alphafold.ebi.ac.uk/api/prediction/{acc}"
   candidates=jd(api)
   candidates=[x for x in candidates if x.get("taxId")==9606 and x.get("uniprotAccession")==acc and x.get("pdbUrl")]
   if not candidates:raise ValueError("No exact human accession AlphaFold model")
   # One largest fragment only; never claim complete fragments or multichain model.
   a=max(candidates,key=lambda x:x.get("uniprotEnd",0)-x.get("uniprotStart",1))
   raw=get(a["pdbUrl"]); out,n,nc=points(read_af(raw),True)
   if len(out)<5:raise ValueError("fewer than 5 valid torsions")
   g["models"].append({"kind":"AlphaFold prediction","id":a["entryId"],"chain":a.get("chainId"),"coverage":(a["uniprotEnd"]-a["uniprotStart"]+1)/max(1,len(a.get("uniprotSequence") or a["sequence"])),"uniprotRange":[a["uniprotStart"],a["uniprotEnd"]],"method":a["toolUsed"],"version":a["latestVersion"],"url":a["pdbUrl"],"mapping":api,"sha256":hashlib.sha256(raw).hexdigest(),"observed":n,"completeBackbone":nc,"points":out,"modelStart":a["sequenceStart"],"modelEnd":a["sequenceEnd"],"sequenceLength":len(a.get("uniprotSequence") or a["sequence"])})
  except Exception as e:g["notes"].append("AlphaFold: "+str(e)[:150])
 g["status"]="Coordinate plots available" if g["models"] else "No verified coordinate points recovered"
 return g
if __name__=="__main__":
 roster=[source_record(g) for g in DATA["genes"]]
 roster += [{"symbol":s,"accession":a,"name":n,"group":"longevity","longevityEvidence":e,"pmid":p} for s,a,n,e,p in STRUCT]
 # selected experimental triple-helix model peptide as contextual, not a mapped human isoform
 roster.sort(key=lambda g:(g["group"]!="intelligence","rare2026" not in g.get("evidence",[]),g["symbol"]))
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  results=[]
  for g in pool.map(calculate,roster):
   results.append(g);print(g["symbol"],[(m["kind"],m["id"],len(m["points"])) for m in g["models"]],flush=True)
   # Atomic-ish incremental checkpoint: independently regenerable.
   Path(OUTPUT+".partial").write_text(json.dumps(results,separators=(",",":")))
 try:
  raw=get("https://files.rcsb.org/download/1CAG.cif.gz"); out,n,nc=points(read_cif(raw,"A"))
  results.append({"symbol":"1CAG","name":"Synthetic collagen-like triple-helix peptide","group":"longevity","accession":None,"longevityEvidence":"Experimental peptide control only; not native aged collagen","status":"Coordinate plots available","models":[{"kind":"Experimental PDB","id":"1CAG","chain":"A","coverage":None,"method":"X-ray diffraction","url":"https://files.rcsb.org/download/1CAG.cif.gz","sha256":hashlib.sha256(raw).hexdigest(),"observed":n,"completeBackbone":nc,"points":out}],"notes":["Triple helix, individual chain A; not a canonical UniProt match."]})
 except Exception as e: print("1CAG control failed",str(e),flush=True)
 Path(OUTPUT).write_text(json.dumps({"schema":1,"source":"https://github.com/InquilineKea/intelligence-neuronal-complexity-atlas/blob/main/data.json","sourceSHA256":hashlib.sha256(Path(SOURCE).read_bytes()).hexdigest(),"columns":["label_seq_id","author_resnum","residue","class","phi","psi","omega_previous","plddt_CA"],"records":results},separators=(",",":")))
