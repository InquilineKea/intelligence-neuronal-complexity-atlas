"""Build substantive, discoverable static reference records from public derived data.
No personalization or claims of causal cognition. Content is identical for humans and crawlers."""
import json,html,re,math,hashlib,collections,urllib.parse,unicodedata
from pathlib import Path
BASE='https://inquilinekea.github.io/intelligence-neuronal-complexity-atlas/'
DATE='2026-12-28'
def load(p):return json.loads(Path(p).read_text())
M=load('mechanism-data.json');C=load('comparison-data.json');A=load('architecture-data.json');E=load('evolution-data.json');R=load('regulation-data.json');X=load('complex-data.json');B=load('complex-summary-data.json');P=load('complex-structures.json')
arch={r['symbol']:r for r in A['records']};evo={r['symbol']:r for r in E['records']};cpx={r['id']:r for r in X['complexes']};pdb={r['id']:r for r in P['structures']}
def esc(v):return html.escape(str(v if v is not None else ''),quote=True)
def url(v):return urllib.parse.quote(str(v),safe='')
def link(h,t):return '<a href="'+esc(h)+'">'+esc(t)+'</a>'
def finite(v):return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
def fmt(v,n=2):return f'{v:,.{n}f}'.rstrip('0').rstrip('.') if finite(v) and isinstance(v,float) else str(v) if finite(v) else 'Not available'
def pp(v):return f'{v:.3g}' if finite(v) else 'Not reported'
def slug(v):return re.sub('[^a-z0-9-]+','-',unicodedata.normalize('NFKD',v).lower()).strip('-') or 'record'
slugs={};used=set()
for g in sorted(M['genes']):
 s=slug(g)
 if s in used:s+='-'+hashlib.sha256(g.encode()).hexdigest()[:6]
 used.add(s);slugs[g]=s
def gene_path(g):return 'genes/'+slugs[g]+'.html'
def complex_path(g):return 'records/'+g.lower()+'.html'
TIERS={'A0':'Human dosage and experimental bridge','A1':'Direct rare genetic and model bridge','A2':'Common-gene and neuronal circuit bridge','B1':'Rare gene with molecular mechanism','B2':'Human cellular association and neural perturbation','B3':'Mechanistic candidate with weaker human link','C1':'Direct rare genetic anchor','C2':'Gene association and human neuronal correlation','D1':'Human statistical gene association','D2':'Domain, locus or neuronal correlation lead','E':'Molecular reference or other source'}
SOURCES={'cognition2017':'https://pmc.ncbi.nlm.nih.gov/articles/PMC5665562/','davies':'https://doi.org/10.1038/s41467-018-04362-x','rare2026':'https://pmc.ncbi.nlm.nih.gov/articles/PMC13754570/','chen':'https://doi.org/10.1038/s41588-023-01398-8','patch':'https://pmc.ncbi.nlm.nih.gov/articles/PMC10345092/','brainspan':'https://www.brainspan.org/','uniprot':'https://www.uniprot.org/','gencode':'https://www.gencodegenes.org/human/','turnover':'https://neuronprofile.com/protein-turnover/','ensembl':'https://www.ensembl.org/','gtex':'https://gtexportal.org/','complex':'https://www.ebi.ac.uk/complexportal/','rcsb':'https://www.rcsb.org/'}
pages=[];geneMeta={};complexMeta={}
def jsonld(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def meta(title,desc,canonical,kind='WebPage',about=None,index=True,citations=None,breadcrumb=None):
 x={'@context':'https://schema.org','@type':kind,'name':title,'description':desc,'url':canonical,'isPartOf':{'@type':'WebSite','name':'Genetics of Intelligence and Neuronal Complexity','url':BASE},'dateModified':DATE}
 if about:x['about']=about
 if citations:x['citation']=list(dict.fromkeys(citations))
 out='<title>'+esc(title)+'</title><meta name="description" content="'+esc(desc)+'"><link rel="canonical" href="'+esc(canonical)+'"><meta name="robots" content="'+('index,follow,max-image-preview:large' if index else 'noindex,follow')+'"><meta property="og:type" content="website"><meta property="og:site_name" content="Genetics of Intelligence and Neuronal Complexity"><meta property="og:title" content="'+esc(title)+'"><meta property="og:description" content="'+esc(desc)+'"><meta property="og:url" content="'+esc(canonical)+'"><meta name="twitter:card" content="summary"><script type="application/ld+json">'+jsonld(x)+'</script>'
 if breadcrumb:
  crumb={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':u} for i,(n,u) in enumerate(breadcrumb)]}
  out+='<script type="application/ld+json">'+jsonld(crumb)+'</script>'
 return out
def nav(prefix=''):
 return '<header class="record-nav"><a href="'+prefix+'index.html">Intelligence and Neuronal Complexity Atlas</a><nav aria-label="Main navigation">'+''.join(link(prefix+h,t) for h,t in [('gene-records.html','Gene directory'),('complex-records.html','Complex directory'),('mechanism.html','Mechanism atlas'),('complexes.html','Assembly explorer'),('gallery.html','3D protein gallery'),('research-guide.html','Research guide')])+'</nav></header>'
def template(path,title,desc,body,about=None,index=True,citations=None,kind='WebPage',directory=None):
 canonical=BASE+path;prefix='../' if '/' in path else ''
 crumb=[('Intelligence and Neuronal Complexity Atlas',BASE)]
 if directory:crumb.append((directory[0],BASE+directory[1]))
 crumb.append((title.split(' | ')[0],canonical))
 text='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'+meta(title,desc,canonical,kind,about,index,citations,crumb)+'<link rel="stylesheet" href="'+prefix+'records.css"></head><body>'+nav(prefix)+'<main id="main">'+body+'</main><footer>Public research evidence, not a personal genotype or clinical prediction. '+link(prefix+'research-guide.html','Methods and sources')+' · '+link('https://github.com/InquilineKea/intelligence-neuronal-complexity-atlas','Open-source code')+'</footer></body></html>'
 Path(path).parent.mkdir(parents=True,exist_ok=True);Path(path).write_text(text,encoding='utf-8')
 if index:pages.append(path)
def table(rows,headers=('Measure','Result')):
 if not rows:return ''
 return '<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(v)+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def section(title,body):
 return '<section><h2>'+esc(title)+'</h2>'+body+'</section>' if body else ''
def fact(label,value,suffix=''):
 return (esc(label),esc(fmt(value)+suffix)) if finite(value) else None
def data_table(rs):
 return table([r for r in rs if r])
def feature_links(g,prefix='../'):
 a=[('mechanism.html','Mechanism evidence'),('comparison.html','Molecular comparison'),('architecture.html','Exons and protein architecture'),('regulation.html','Regulation and sQTLs'),('evolution.html','Orthologs and dN/dS'),('protein-workbench.html','Protein chemistry and turnover'),('gallery.html','Interactive 3D model'),('complexes.html','Assemblies'),('cognition.html','Cognition studies')]
 a.append(('network.html','Molecular network'))
 return '<div class="record-buttons">'+''.join(link(prefix+f+'?gene='+url(g),t) for f,t in a)+'</div>'
def gene_record(g,z):
 m=C['genes'][g];v=m['metrics'];d=m['details'];a=arch.get(g,{});b=B['genes'].get(g,{});lanes=z['lanes'];u=z.get('mechanism');cit=[];name=z.get('name') or g;acc=z.get('accession')
 covered=sum(bool(x) for x in m['coverage'].values());direct=lanes['rareDirect'] or lanes['commonGene'];contextual=not direct and not lanes['rareCombined'] and not lanes['patchIntelligence']
 # A one-row source record remains navigable, but not promoted as a thin standalone search result.
 indexable=bool(u or covered>=3 or (direct and covered>=2))
 subtype='cognitive association evidence' if direct else 'molecular reference evidence' if contextual else 'neuronal molecular evidence'
 title=f'{g} — {subtype}, protein biology and assemblies | Intelligence and Neuronal Complexity Atlas'
 descriptor=f'{g} ({name}): public {TIERS[z["tier"]].lower()}, '+('reviewed protein structure, ' if acc else '')+'gene architecture, expression, regulatory and assembly evidence where available. Not a causal or personal prediction.'
 desc=descriptor[:260]
 top='<p class="breadcrumb">'+link('../index.html','Intelligence and Neuronal Complexity Atlas')+' / '+link('../gene-records.html','Gene records')+' / '+esc(g)+'</p><header class="record-hero"><div class="kicker">PUBLIC HUMAN GENE REFERENCE</div><h1>'+esc(g)+'</h1><p class="lead">'+esc(name)+'</p><p class="badge">'+esc(TIERS[z['tier']])+'</p>'
 if acc:top+='<p>Reviewed reference accession: '+link('https://www.uniprot.org/uniprotkb/'+url(acc)+'/entry',acc)+' · '+esc(m.get('anchor') or 'Stable gene ID not reconciled')+'</p>'
 top+='<p>This evidence record separates population association, molecular mechanism, experimental model and missing data. It does not describe an individual’s genetic profile or predict cognitive ability.</p>'+feature_links(g)+'</header>'
 human=[]
 if z['rare2026']:
  r=z['rare2026'];cit.append(SOURCES['rare2026']);human.append('<p><strong>2026 rare variant gene test.</strong> '+esc('Observed FIS significant' if r['observedSignificant'] else 'Observed/imputed combined result only')+'. Most significant reported test: '+esc(r['phenotype']+'; '+r['mask']+'; '+r['test'])+'; p='+esc(pp(r['p']))+'; '+str(r['carriers'])+' carriers. '+(f'Reported beta {esc(fmt(r["betaSD"],3))} SD. ' if r['betaSD'] is not None else 'No signed beta from this omnibus test. ')+link(SOURCES['rare2026'],'Primary study')+'.</p>')
 if z['chen2023']:
  cit.append(SOURCES['chen']);human.append('<h3>Observed rare-variant cognitive phenotypes (2023)</h3>'+table([(esc(k),esc(pp(r['p'])),esc(fmt(r['betaSD'],3)),str(r['carriers']),esc('Phenotype-specific threshold passed' if r['phenotypeSignificant'] else 'Not significant')) for k,r in z['chen2023'].items()],('Phenotype','p-value','Standardized beta','Carriers','Gate'))+'<p>RT means reaction time; positive values mean slower responses. Education-only results excluded. UK Biobank samples may overlap across years. '+link(SOURCES['chen'],'Primary exome study')+'.</p>')
 if z['common2017']:cit.append(SOURCES['cognition2017']);human.append('<p>2017 study: '+esc(z['common2017'])+'. '+link(SOURCES['cognition2017'],'Study and mapping method')+'.</p>')
 if z['davies']:cit.append(SOURCES['davies']);human.append('<p>Davies et al. 2018 measured cognitive function gene-based result(s): '+esc(', '.join(pp(t['p']) for t in z['davies']))+'. '+link(SOURCES['davies'],'Primary study')+'. Gene-level association does not establish the causal gene or variant.</p>')
 if z['easGene']:
  human.append('<h3>Direct child domain-specific measures</h3>'+table([(esc(t['phenotype']),esc(t['study']),esc(t['method']),esc(pp(t['p']))) for t in z['easGene']],('Task','Source','Method','p'))+'<p>'+link('../cognition.html?gene='+url(g),'Underlying East Asian study-specific records')+'. Specific cognitive tasks are not interchangeable with general cognitive ability.</p>')
 if z['patch']:
  cit.append(SOURCES['patch']);human.append('<h3>Human neuronal expression and morphology</h3>'+table([(esc('Total dendritic length' if k=='tdl' else 'Action-potential metric'),esc(fmt(t['r'],3)),esc(pp(t['p'])),esc(t['set'])) for k,t in z['patch'].items()],('Measured neuronal feature','Correlation r','p','Selection set'))+'<p>Expression correlation, not a causal allele effect. Intelligence-tagged and EA/HAR-only selections remain distinct. '+link(SOURCES['patch'],'Human cortical Patch-seq study')+'.</p>')
 if not human:human.append('<p>No independently verified directly measured general cognitive gene association is present in the captured source records. Other molecular biology may still be important. The interactive source views preserve exploratory and clinical evidence separately.</p>')
 parts=[top,section('Human association and neuronal evidence',''.join(human))]
 if u:
  mech='<p><strong>'+esc(u['mechanism'])+'</strong> · '+esc(u['protein'])+'. '+esc(u['neural'])+'</p>'
  for t in u['studies']:
   cit.append(t['url']);mech+='<article class="evidence"><h3>'+link(t['url'],t['type']+' (PMID '+t['id']+')')+'</h3><p>'+esc(t['system'])+'</p><p>'+esc(t['finding'])+'</p><p class="caution">Limit: '+esc(t['limit'])+'</p></article>'
  parts.append(section('Selected gene-specific mechanism experiments',mech))
 protein=[]
 if acc:
  cit.append('https://www.uniprot.org/uniprotkb/'+acc+'/entry')
  pr=[fact('Reviewed reference protein length',v.get('aaLength'),' aa'),fact('Theoretical mass',v.get('massKda'),' kDa'),fact('Annotated protein domains',v.get('domains')),fact('Length reference percentile',v.get('lengthPct'),'%')]
  protein.append(data_table(pr))
  if d.get('function'):protein.append('<p>'+esc(d['function'])+'</p><p class="small">Functional annotation: '+link('https://www.uniprot.org/uniprotkb/'+url(acc)+'/entry','reviewed UniProt entry')+'.</p>')
  if d.get('loc'):
   protein.append('<h3>Compartment annotations</h3>'+table([(esc(k),str(n)) for k,n in d['loc'].items() if n>0],('Annotation category','Distinct matched terms'))+'<p>Annotation counts are not location probabilities.</p>')
  if a.get('protein') and a['protein'].get('accession')==acc:
   feats=a['protein'].get('features',[])[:30]
   if feats:protein.append('<h3>Reviewed sequence features</h3>'+table([(esc(t['type']),esc(str(t['start'])+'–'+str(t['end'])),esc(t['description'])) for t in feats],('Feature','Positions','Description'))+('<p><a href="../architecture.html?gene='+url(g)+'">Full feature track ↗</a></p>' if len(a['protein']['features'])>30 else ''))
  parts.append(section('Protein architecture and cellular localization',''.join(protein)))
 geneRows=[fact('Representative coding-transcript exons',v.get('canonicalExons')),fact('Annotated coding transcripts',v.get('codingTranscripts')),fact('Additional donor sites',v.get('extraDonors')),fact('Additional acceptor sites',v.get('extraAcceptors')),fact('Additional junctions',v.get('extraJunctions')),fact('Junction count human-reference percentile',v.get('junctionPct'),'%')]
 if any(geneRows):
  cit.append(SOURCES['gencode']);parts.append(section('Gene structure and splicing architecture',data_table(geneRows)+'<p>GENCODE v49; alternative annotated junctions are not necessarily abnormal or simultaneously expressed. '+link('../architecture.html?gene='+url(g),'Explore exon structure')+'.</p>'))
 bio=[fact('Mean measured neuronal protein half-life',v.get('halfLife'),' days'),fact('Cortical neuronal half-life',v.get('corticalHalfLife'),' days'),fact('Motor neuronal half-life',v.get('motorHalfLife'),' days'),fact('Sulfur-residue fraction',v.get('sulfurFraction'),'%'),fact('Sulfur composition human-reference percentile',v.get('sulfurPct'),'%'),fact('SRSF1 significant rMATS rows',v.get('srsf1Sig')),fact('SRSF1 tested rMATS rows',v.get('srsf1Tested'))]
 if any(bio):
  cit.append(SOURCES['turnover']);parts.append(section('Protein turnover, reference chemistry and splice perturbation',data_table(bio)+'<p>Turnover is measured in human iPSC-derived neurons, not in vivo lifetime. Composition is a chemical proxy only, not damage probability; SRSF1 measurements are in non-neuronal transformed cell lines. '+link('../protein-workbench.html?gene='+url(g),'View assays and residue-level geometry')+'.</p>'))
 orth=[]
 for k in ['chimp','gorilla','macaque','mouse']:
  if finite(v.get(k+'Identity')):orth.append((esc(k.capitalize()),esc(fmt(v[k+'Identity'])+'%'),esc(fmt(v.get(k+'Omega'),4))))
 if orth:
  cit.append(SOURCES['ensembl']);parts.append(section('Ortholog conservation and pairwise coding evolution',table(orth,('Reference species','Human protein identity','Pairwise dN/dS where valid'))+'<p>Ensembl high-confidence one-to-one orthologs; dN/dS is gated pairwise, not a human-lineage-specific rate. '+link('../evolution.html?gene='+url(g),'Explore coding windows')+'.</p>'))
 reg=[fact('CNS cis-eGene tissues',v.get('brainE')),fact('CNS cis-sGene tissues',v.get('brainS')),fact('Brain-associated super-enhancer source intervals',v.get('se')),fact('TFs with activation reference',v.get('activationTF')),fact('HAR overlap records across two datasets',v.get('harOverlap'))]
 if any(reg):
  cit.append(SOURCES['gtex']);parts.append(section('Regulatory context',data_table(reg)+'<p>Regulatory association, annotation overlap and TF reference counts do not identify causal cognitive pathways. '+link('../regulation.html?gene='+url(g),'Open tissue-specific evidence')+'.</p>'))
 cx=d.get('development',{}).get('CORTEX',[])
 if cx:
  cit.append(SOURCES['brainspan']);parts.append(section('Cortical developmental RNA expression',table([(esc(C['meta']['stages'][i]['label']),esc(fmt(r[0])),str(r[3])) for i,r in enumerate(cx) if r and finite(r[0])],('Developmental stage','Donor-balanced median RPKM','Donors'))+'<p>Cross-sectional BrainSpan RNA summaries are not longitudinal protein concentration. '+link('../comparison.html?gene='+url(g),'Compare region-specific expression')+'.</p>'))
 if b.get('complexCount') is not None or b.get('structures') or b.get('sourceSubunit'):
  cit.append(SOURCES['complex']);cc=[fact('Curated complex records',b.get('complexCount')),fact('Physical interaction evidence records',b.get('physicalCount')),fact('Largest known protein chain copy count',b.get('maxKnownCopies')),fact('Largest distinct canonical protein count',b.get('maxDistinct')),fact('Unique curated co-members',b.get('coMembers')),fact('Largest selected deposited protein chains',b.get('maxPdbProteinChains'))]
  h=data_table(cc)
  if b.get('sourceSubunit'):h+='<p>'+esc(b['sourceSubunit'])+'</p><p class="small">Reviewed subunit/interaction annotation; transient partners and inferred associations are not counted as known assemblies.</p>'
  if b.get('ids'):
   ordered=sorted((cpx[id] for id in b['ids'] if id in cpx),key=lambda r:(not r['physical'],-(r['proteinCopies'] or 0),r['id']))
   h+='<ul class="record-list">'+''.join('<li>'+link('../'+complex_path(r['id']),r['name'])+' · '+esc(r['type'])+' · '+('physical interaction' if r['physical'] else 'reconstruction')+'</li>' for r in ordered[:12])+'</ul>'
   if len(ordered)>12:h+='<p>'+link('../complexes.html?gene='+url(g),'All '+str(len(ordered))+' complex records')+'</p>'
  if b.get('structures'):h+='<h3>Selected experimental structure records</h3><ul>'+''.join('<li>'+link('https://www.rcsb.org/structure/'+r['id'],r['id'])+' · '+esc(pdb[r['id']]['title'])+' · '+('exact parent accession' if r['exactAccession'] else 'homologous/construct example')+'</li>' for r in b['structures'])+'</ul>'
  h+='<p>'+link('../complexes.html?gene='+url(g),'Explore assembly composition and actual structures')+'. Source record count and copy number are not a cognitive-causality score.</p>'
  parts.append(section('Protein complexes and experimental assemblies',h))
 if m.get('held'):
  parts.append(section('Identifier reconciliation and held data','<p>Some data layers use a different stable gene identifier than the integrated anchor: '+esc(', '.join(m['held']))+'. They are not merged into combined measurements. '+link('../comparison.html?gene='+url(g),'Inspect source IDs')+'.</p>'))
 parts.append(section('Evidence interpretation','<p>Coverage: '+str(covered)+' of nine integrated data layers. The public source evidence tier reflects the type of human association and reviewed experiments, not a probability of effect. Missing records are not evidence of absence.</p>'))
 about={'@type':'DefinedTerm','name':g,'description':name}
 if acc:about['sameAs']='https://www.uniprot.org/uniprotkb/'+acc+'/entry'
 template(gene_path(g),title,desc,''.join(parts),about,indexable,cit,directory=('Gene directory','gene-records.html'))
 geneMeta[g]={'indexable':indexable,'name':name,'tier':z['tier'],'coverage':covered,'path':gene_path(g)}
for g,z in M['genes'].items():gene_record(g,z)
# Only complexes with actual atlas accessions, rather than unrelated thin duplicate listings.
rel={id for g,z in B['genes'].items() for id in z['ids']}
for id in sorted(rel):
 z=cpx[id];title=z['name']+' ('+id+') — protein complex and stoichiometry | Intelligence and Neuronal Complexity Atlas';desc=z['name']+': '+str(z['distinctProteins'])+' distinct canonical protein accessions, '+(str(z['proteinCopies'])+' known protein copies' if z['proteinCopies'] is not None else 'copy count not resolved')+'. Curated human Complex Portal evidence and source references.'
 h='<p class="breadcrumb">'+link('../complex-records.html','Complex directory')+' / '+esc(id)+'</p><header class="record-hero"><div class="kicker">CURATED HUMAN COMPLEX</div><h1>'+esc(z['name'])+'</h1><p class="lead">'+esc(id)+' · '+esc(z['type'])+'</p><p>Complex Portal evidence: '+esc(z['evidenceCode'])+' · '+('physical interaction evidence' if z['physical'] else 'curated reconstruction, not direct physical confirmation')+'. '+link('https://www.ebi.ac.uk/complexportal/complex/'+id,'Source record')+'.</p><p>'+link('../complexes.html?gene='+url(next((g for g,b in B['genes'].items() if id in b['ids']),'CACNA1A'))+'&complex='+url(id),'Open assembly explorer')+'</p></header>'
 h+=section('Protein copy count and composition',data_table([fact('Distinct parent protein accessions',z['distinctProteins']),fact('Distinct protein/proteoform identifiers',z['distinctProteoforms']),fact('Known expanded protein copies',z['proteinCopies']),fact('Protein-only canonical theoretical mass',z['proteinMassKda'],' kDa')])+'<p>Unknown multiplicity is not zero. Nonprotein and nested source participants: '+esc(z['rawParticipants'])+'. Copy counts are protein-only and do not establish native stoichiometry for every cell state.</p>')
 members=[]
 for p in z['proteins']:
  q=X['partners'].get(p['base'],{});atlas=q.get('atlasGenes',[])
  members.append((link('https://www.uniprot.org/uniprotkb/'+url(p['base'])+'/entry',q.get('symbol') or p['base']),esc(p['id']),esc(p['n'] if p['n'] is not None else 'Unknown'),', '.join(link('../'+gene_path(g),g) for g in atlas) or '—'))
 h+=section('Documented protein participants',table(members,('Protein','Source identifier','Copy count','Atlas record')))
 if z['assemblyNote']:h+=section('Curated assembly note','<p>'+esc(z['assemblyNote'])+'</p>')
 if z['pdb']:h+=section('Structural cross-references','<ul>'+''.join('<li>'+link('https://www.rcsb.org/structure/'+p['id'],p['id'])+' · '+esc(p['relation'])+'</li>' for p in z['pdb'])+'</ul><p>A deposited structure can be a subset, related assembly or construct. Preserve the relationship qualifier.</p>')
 if z['pmids']:h+=section('Publications','<ul>'+''.join('<li>'+link('https://pubmed.ncbi.nlm.nih.gov/'+p+'/', 'PubMed '+p)+'</li>' for p in z['pmids'])+'</ul>')
 h+=section('Interpretation','<p>Complex co-membership is not a direct interaction edge, relative expression or influence on cognition. The evidence code, source date and complete participant list are shown for transparent follow-up.</p>')
 template(complex_path(id),title,desc,h,{'@type':'DefinedTerm','name':z['name'],'termCode':id,'sameAs':'https://www.ebi.ac.uk/complexportal/complex/'+id},True,['https://www.ebi.ac.uk/complexportal/complex/'+id],directory=('Complex directory','complex-records.html'))
 complexMeta[id]={'path':complex_path(id),'name':z['name'],'type':z['type'],'physical':z['physical'],'copies':z['proteinCopies']}
# Direct HTML directories: ordinary links, no script required. Optional client filtering only hides rows.
geneList='<header class="record-hero"><div class="kicker">SEARCHABLE SCIENTIFIC RECORDS</div><h1>Human gene reference directory</h1><p class="lead">1,048 source records from measured-cognition and cortical-neuron research, with molecular reference context. Each page contains gene-specific public evidence, source links and transparent missing data; none contains personal genomic data.</p><p>'+str(sum(x['indexable'] for x in geneMeta.values()))+' substantive records eligible for indexing. Lower-coverage records remain available for navigation but are marked noindex.</p><label>Filter by gene, protein name, or evidence tier<input type="search" data-directory-search placeholder="KDM5B, GRM3, chromatin…"></label><p data-directory-counter>'+str(len(geneMeta))+' records</p></header>'
groups=collections.defaultdict(list)
for g,z in geneMeta.items():groups[g[0].upper()].append((g,z))
geneList+='<nav class="alphabet" aria-label="Browse letters">'+''.join(link('#letter-'+url(k),k) for k in sorted(groups))+'</nav>'
for k,rr in sorted(groups.items()):
 geneList+='<section data-directory-group id="letter-'+esc(k)+'"><h2>'+esc(k)+'</h2><ul class="directory-grid">'+''.join('<li data-directory-row><a href="'+esc(z['path'])+'"><strong>'+esc(g)+'</strong> · '+esc(z['name'])+'</a><small>'+esc(TIERS[z['tier']])+' · '+str(z['coverage'])+' / 9 evidence layers'+(' · limited record' if not z['indexable'] else '')+'</small></li>' for g,z in rr)+'</ul></section>'
geneList+='<script src="record-directory.js" defer></script>'
template('gene-records.html','Human gene directory — measured cognition, neuronal biology and molecular evidence | Intelligence and Neuronal Complexity Atlas','Browse 1,048 gene-specific public research records with protein structure, expression, splicing, evolution, regulation, curated complexes, citations and coverage information.',geneList,{'@type':'DefinedTerm','name':'Public human gene reference directory'},True,kind='CollectionPage')
complexList='<header class="record-hero"><div class="kicker">HUMAN COMPLEX PORTAL RECORDS</div><h1>Protein complex reference directory</h1><p class="lead">'+str(len(complexMeta))+' curated human complex records that contain at least one atlas protein. Each page provides the source participant list, known protein stoichiometry, evidence type, references and links to the interactive viewer.</p><p>Unknown copy counts are retained as unknown; inferred reconstruction is not direct physical confirmation.</p><label>Filter by name, record identifier or assembly class<input type="search" data-directory-search placeholder="NMDA, heterotrimer, CPX-285…"></label><p data-directory-counter>'+str(len(complexMeta))+' records</p></header>'
cg=collections.defaultdict(list)
for id,z in complexMeta.items():cg[z['type']].append((id,z))
for typ,rr in sorted(cg.items()):
 complexList+='<section data-directory-group><h2>'+esc(typ)+'</h2><ul class="directory-grid">'+''.join('<li data-directory-row>'+link(z['path'],z['name'])+'<small>'+esc(id)+' · '+('physical interaction evidence' if z['physical'] else 'curated reconstruction')+' · '+('unknown' if z['copies'] is None else str(z['copies']))+' protein copies</small></li>' for id,z in sorted(rr,key=lambda x:x[1]['name']))+'</ul></section>'
complexList+='<script src="record-directory.js" defer></script>'
template('complex-records.html','Human protein complex directory — curated stoichiometry and assembly evidence | Intelligence and Neuronal Complexity Atlas','Search atlas-relevant curated human complexes by exact participants, number of protein copies, evidence category and experimental structural references.',complexList,{'@type':'DefinedTerm','name':'Human protein complex records'},True,kind='CollectionPage')
modules={
 'index.html':('Genetics of Intelligence and Neuronal Complexity — Human cortical neurons, physiology and molecular biology','Explore public human measured-cognition genetics, human cortical neuron morphology, electrophysiology, developmental molecular biology and a linked protein evidence atlas.','The atlas integrates 1,048 source gene records across research cohorts and molecular reference protein observations. Interactive neuron morphology, dendritic cable behavior, study-linked evidence and accessible source records are separate views.'),
 'pathways.html':('Neuronal Pathways and Developmental Brain Expression Atlas','Interactive human neuronal pathways, Reactome, GO and BrainSpan developmental RNA profiles with a neuron explorer and donor-balanced regional expression summaries.','Explore glutamate signaling, synaptic transmission, axonal development, ion channels, protein trafficking and other cellular processes with direct links to source evidence and developmental RNA.'),
 'cognition.html':('Measured Cognitive Ability Genetics — Human and East Asian GWAS Evidence','Explore directly measured cognitive phenotypes, East Asian language and mathematics genetics, rare variants, gene-based association results and study-specific evidence.','Nine distinct East Asian research sources are separated by cognitive domain and study design; education-only GWAS are excluded from the expanded measured-cognition layer. Davies 2018 reported 709 gene-test rows, 708 unique symbols. Clinical and aging outcomes are separate.'),
 'architecture.html':('Human Gene and Protein Architecture — Exons, Splicing, TFs and HARs','GENCODE transcript and splice junction architecture, reviewed protein sequence properties, transcription factor activation references and human accelerated region overlaps.','Compare exon counts, donor and acceptor sites, protein domains and gene span to whole-proteome reference statistics. Human accelerated region overlap is not proof of a causal target.'),
 'evolution.html':('Human Brain Protein Evolution — Orthologs and Pairwise dN/dS','Explore human, chimpanzee, gorilla, macaque and mouse protein orthologs, sequence identity, gated pairwise dN/dS and coding-region conservation windows.','984 atlas coding genes have mapped current Ensembl primary identifiers; 928 have at least one conservatively gated pairwise coding rate estimate. Pairwise estimates are not human-lineage-specific selection statistics.'),
 'regulation.html':('Brain Gene Regulatory Evidence — GTEx eQTL, sQTL and Super-Enhancers','Evidence-linked human brain cis eQTL and sQTL tissue associations, trans-regulatory records, dbSUPER candidate enhancer links and source-specific uncertainty.','Study evidence includes significant adult brain eGene and sGene status and super-enhancer candidate links. These are not proof of causal allele action or gene expression in a particular person.'),
 'protein-workbench.html':('Human Neuronal Protein Workbench — Structure, Turnover and Residue Chemistry','Actual public AlphaFold coordinates, reviewed protein localization, measured iPSC-neuron protein turnover, SRSF1 perturbation and solvent accessibility of oxidation-sensitive residues.','Inspect actual structure coordinates and residue pLDDT, measured neuronal half-life, Cys/Met/Trp solvent-accessibility geometry, and non-neuronal SRSF1 knockdown matched evidence. Chemical composition and exposure are not damage probabilities.'),
 'comparison.html':('Molecular Evidence Landscape — Brain Protein Comparison','Compare public molecular evidence across genes: measured neuronal turnover, gene structures, oxidative chemistry, QTLs, protein conservation, complex membership and matched reference proteins.','Pin up to six proteins, compare nine evidence layers, matched human references, real developmental RNA traces, and assembly descriptors. Source identity discrepancies and missingness are explicit.'),
 'mechanism.html':('Cognitive Mechanism Evidence Atlas — Ranked Research Candidates','Evidence-based prioritization of measured cognitive ability gene associations, human neuronal phenotypes and primary neural or molecular perturbation studies.','Current strongest reviewed convergent bridges include KDM5B, CACNA1A, KCNMA1, GRM3 and NSF. Human rare tests, common gene tests, expression correlations and animal experiments are separate evidence types; there is no personal cognitive prediction.'),
 'gallery.html':('Brain Protein Structure Gallery — Paired Interactive Molecular Models','View real public AlphaFold protein coordinates side by side with WebGL molecular ribbons, atom views, residue confidence, verified sequence features and CPU fallback.','Select any mapped reference protein, compare model geometry and sequence domains with another protein, and follow evidence links. Unrelated proteins are not forcibly superimposed, and model confidence is not measured dynamics.'),
 'network.html':('Brain Protein Molecular Network — Curated Complex and Pathway Co-membership','Explore exact accession-mapped brain protein co-membership in curated physical-evidence complexes and Reactome pathway records, trace shortest database routes and inspect source evidence.','The interactive network distinguishes exact Complex Portal physical-evidence records, other curated assemblies and Reactome membership. Browse the molecular neighborhood of NMDA receptor subunits, protein trafficking, channels and chromatin regulators. Each edge is source co-membership, not a direct interaction or causal path.'),
 'complexes.html':('Human Multiprotein Assemblies — Heterotrimers, Stoichiometry and Complexity','Explore curated human protein complexes, homo- and hetero-oligomer copy counts, experimental PDB biological assemblies, gene membership and protein-complexity descriptors.','The curated Complex Portal release contains 2,533 human records, 1,157 physical evidence entries and 251 known heterotrimers. Eighteen actual experimental assemblies include CaV2.1 heterotrimers, BK channel complexes, NMDA receptors and spliceosomal machinery.')
}
for f,(t,desc,summary) in modules.items():
 path=Path(f);s=path.read_text()
 # Maintain one canonical and description, preserve scripts/app elements.
 s=re.sub(r'<!--ATLAS-SEO-BEGIN-->.*?<!--ATLAS-SEO-END-->','',s,flags=re.S)
 s=re.sub(r'<title>.*?</title>','',s,count=1,flags=re.S|re.I)
 s=re.sub(r'<meta\s+name=["\']description["\'][^>]*>','',s,count=1,flags=re.I)
 s=re.sub(r'<link\s+rel=["\']canonical["\'][^>]*>','',s,count=1,flags=re.I)
 canonical=BASE if f=='index.html' else BASE+f
 block='<!--ATLAS-SEO-BEGIN-->'+meta(t+' | Intelligence and Neuronal Complexity Atlas' if f!='index.html' else t,desc,canonical,'WebApplication',{'@type':'DefinedTerm','name':t},True)+'<!--ATLAS-SEO-END-->'
 s=s.replace('</head>',block+'</head>',1)
 s=re.sub(r'<!--ATLAS-DISCOVERY-BEGIN-->.*?<!--ATLAS-DISCOVERY-END-->','',s,flags=re.S)
 discovery='<!--ATLAS-DISCOVERY-BEGIN--><section aria-label="Public scientific directory" style="max-width:1000px;margin:22px auto;padding:16px;border:1px solid #42617a;border-radius:12px;background:#14283b;color:#e3edf4"><h2>About this research view</h2><p>'+esc(summary)+'</p><p>'+link('gene-records.html','Search all human gene reference records')+' · '+link('complex-records.html','Browse individual curated protein complexes')+' · '+link('research-guide.html','Research methods, citations and limits')+' · '+link('sitemap.xml','XML sitemap')+'</p>'+('<p>Read the leading evidence records: '+ ' · '.join(link(gene_path(g),g) for g in ['KDM5B','KCNMA1','CACNA1A','GRM3','NSF'])+'</p>' if f in ['index.html','mechanism.html','gallery.html'] else '')+'</section><!--ATLAS-DISCOVERY-END-->'
 if '</main>' in s:s=s.replace('</main>',discovery+'</main>',1)
 else:s=s.replace('</body>',discovery+'</body>',1)
 path.write_text(s,encoding='utf-8');pages.append('' if f=='index.html' else f)
guide='<header class="record-hero"><div class="kicker">PUBLIC SCIENCE · DOCUMENTED METHODS</div><h1>How to use the Intelligence and Neuronal Complexity Atlas</h1><p class="lead">A reference atlas of measured-cognition genetics, human neuron biology and molecular protein properties. These pages expose the exact public source records and limitations alongside the interactive scientific explorations.</p></header>'
for f,(t,desc,summary) in modules.items():
 guide+=section(t,'<p>'+esc(summary)+'</p><p>'+link(f,'Open interactive view ↗')+'</p>')
guide+=section('Research directories and primary sources','<p>'+link('gene-records.html','Gene-specific public records')+' · '+link('complex-records.html','Individual curated complex records')+' · '+link('sitemap.xml','XML sitemap')+'</p><ul>'+''.join('<li>'+link(u,k)+'</li>' for k,u in SOURCES.items())+'</ul><p>Read the <a href="https://github.com/InquilineKea/intelligence-neuronal-complexity-atlas">source repository</a> for reproducible data extraction, source-specific thresholds, checksums and browser tests. These are public references; no personal health or genetic data appear in the atlas.</p>')
template('research-guide.html','Research guide and source methods — Intelligence and Neuronal Complexity Atlas','Public source guide to the Intelligence and Neuronal Complexity Atlas: study design, gene-specific evidence, protein architecture, evolutionary conservation, regulation, neuronal turnover and assemblies.',guide,kind='WebPage')
# GitHub Pages user-visible 404 with noindex; actual status is determined by hosting.
Path('404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Record not found | Intelligence and Neuronal Complexity Atlas</title><meta name="robots" content="noindex,follow"><link rel="stylesheet" href="/intelligence-neuronal-complexity-atlas/records.css"></head><body><main><h1>Record not found</h1><p>Return to the <a href="/intelligence-neuronal-complexity-atlas/gene-records.html">gene directory</a>, <a href="/intelligence-neuronal-complexity-atlas/complex-records.html">complex directory</a> or <a href="/intelligence-neuronal-complexity-atlas/">atlas home</a>.</p></main></body></html>')
unique=sorted(set(pages));xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+esc(BASE+p)+'</loc><lastmod>'+DATE+'</lastmod></url>\n' for p in unique)+'</urlset>\n';Path('sitemap.xml').write_text(xml)
Path('search-record-manifest.json').write_text(json.dumps({'base':BASE,'date':DATE,'geneRecords':geneMeta,'complexRecords':complexMeta,'indexableUrls':unique,'nonIndexableGeneRecords':sum(not x['indexable'] for x in geneMeta.values())},ensure_ascii=False,separators=(',',':')))
print('Generated',len(geneMeta),'gene pages;',len(complexMeta),'complex pages;',len(unique),'indexable canonical URLs;',sum(not x['indexable'] for x in geneMeta.values()),'low-coverage nonindexable gene pages.')
