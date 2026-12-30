# Genetics of Intelligence and Neuronal Complexity

A public educational evidence atlas. It separates population-level gene associations,
rare coding-variant gene tests, and gene expression linked to human neuronal morphology.
No individual predictions, private sequence, or personal genotype data.

**Data:** 140 exact study symbols (52 Sniekers/Posthuma 2017; 26 van den Berg/Abdellaoui/Martin 2026;
62 Driessens/Goriounova 2023). These three selected source rosters do not share an exact symbol,
which says nothing about the overlap of broader candidate-gene sets or biological mechanisms.
One 2017 locus is noncoding (ATP2A1-AS1). Reviewed human UniProtKB protein accessions map 139
entries; 135 have at least one classified compartment annotation. General cell membrane is never
interpreted as a spine. Experimental/inferred annotation tiers preserve the database's source
and evidence codes and are not direct adult human cortical-neuron localization measurements.

## Reproduction / provenance

The compact data file contains factual source table values and database annotations. Study symbols and
publication numerical facts are not personal data. No raw participant IDs or individual intelligence
scores are included. Original source citations, methods and caveats are displayed in the UI.

- [2017 common-variant paper](https://doi.org/10.1038/ng.3869). Original
  [Supplementary Note](https://pmc-oa-opendata.s3.amazonaws.com/PMC5665562.1/NIHMS871043-supplement-1.docx)
  "Gene Summaries for implicated genes" provides 47 significant MAGMA genes plus the last
  five single-SNP-only genes. The exact source list is extracted in document order.
- [2026 rare-variant paper, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13754570/#Tab2).
  The study is published 5 Oct 2026; 26 significant genes (FDR <1%) across observed and
  combined fluid-intelligence scores, not 26 individual variants. Table 2 values are transcribed
  in `extract.py`; omnibus SKAT-O coefficients remain null, never fabricated. The 5 observed-only
  threshold-pass indicators come from the paper text, independently of most-significant test type.
- [2023 RNA/neuronal phenotype paper](https://doi.org/10.1038/s41467-023-39946-9) and
  [original source-data workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10345092.1/41467_2023_39946_MOESM4_ESM.xlsx).
  Figures 3E and 4G contain selected 42 TDL and 33 AP gene rows (13 overlap, union 62). Source
  R² and sign of the t statistic give signed r. These are expression associations, not genetic
  perturbation effects. Figure 3A has 110 numeric TDL cells matching article caption n.
  Figure 4C workbook has 258 numeric AP values (group n 53/85/53/27/14/26) whereas caption
  reports 182 analyzed cells (43/54/26/21/12/26); the web viewer prominently labels this discrepancy
  and does not assert the raw workbook is the exact analysed sample.
- [2018 Goriounova/Mansvelder eLife study](https://elifesciences.org/articles/41714) and
  [public Dryad dataset](https://doi.org/10.5061/dryad.83dv5j7) linked in separate direct human-neuron
  measurement section. No individual intelligence scores are imported.
- Reviewed human UniProtKB / GO location evidence retrieved 28 Dec 2026. `extract.py`
  uses the primary UniProt REST API and preserves accessions, source terms and evidence. Reviewed
  current symbols match six historical aliases (CCDC101, SEPT3, SEPT4, EFTUD1, FAM109B, TROVE2).
  Experimental annotation means experimental GO codes (including high-throughput codes)
  or UniProt ECO:0000269, but tissue/cell/species-specific interpretation requires reading primary citation.
  No claimed universal neuron localization or causal mechanistic map.

Recreate `data.json` by downloading primary Supplementary Note as `sniekers1.docx` and 2023
workbook as `goriounova-source.xlsx` into a temporary directory alongside `extract.py`, running
Python 3 with internet access for UniProt, then copying the generated `atlas-data.json` over
`data.json`. UniProt snapshots may change over time. No third-party npm dependencies.
All original publication and database links are available in the application.

```sh
python3 -m http.server 8080
node test.cjs
```

## Modeling notes
The branching geometry lab is a deterministic illustrative 2-D tree, not a reconstruction and not
a model of intelligence or any gene perturbation. Its cumulative length and Sholl circle intersections
are computed from drawn segments. TDL and AP figures display separately sourced cell measurements.

The passive cable workbench uses an explicit synthetic tree with segment axial conductance and
half-segment membrane leaks, steady 1 pA distal stimulation, and exact tree elimination of the
linear Kirchhoff system. It reports soma/tip voltage, input resistance and current-conservation
residuals; Rall-type radius exponents, axial resistivity and membrane resistance are adjustable.
It is an educational passive steady-state coarse compartment model, not active spiking or a
mechanistic model of the associated genes. Analytical and current-conservation tests are included.

## Pathways & developmental expression workbench

Open [pathways.html](pathways.html). The original 140 study symbols are preserved;
42 reviewed canonical molecular machinery context proteins are separately
marked as **not** members of the three selected study rosters. NRXN1 uses its
reviewed long alpha representative Q9ULB1, not every isoform.

- Reactome release 99 human UniProt-to-pathway all-level mapping plus hierarchy:
  1,973 distinct gene–pathway pairs across 696 pathways, evidence-code sets
  retained (2,397 raw mapping rows). Gene Ontology P/F cross-references from
  reviewed UniProt records: 2,714 annotations, with evidence attribution.
  Sixteen transparent module definitions use exact roots plus descendant
  is_a/part_of GO paths (no regulates traversal) and Reactome hierarchy.
  Molecular routes are explanatory stations, not inferred physical interactions.
- BrainSpan RNA-seq Gencode v10 gene-level RPKM source ZIP:
  https://brainspan.org/api/v2/well_known_file_download/267666525 ;
  SHA256 c0e7293bcffde300272b56643ac17706268f4d4617eb5975f3fe8e2dd38b3b66 .
  52,376 source rows, 524 tissue samples, 42 donors, 26 sampled structures.
  Exact stable Ensembl (or Entrez) matching: 139 study genes, 42 companion
  genes. ATP2A1-AS1 missing; three historical symbols matched through stable IDs.
  The public derived data contain **only donor-balanced age-bin/region
  median, quartiles, donor count, tissue count**, rounded to five significant
  digits. No donor IDs or raw sample-level profiles. A pooled neocortex
  computes median among sampled cortical regions within donor before between
  donor aggregation; its changing composition is explicitly labeled.
  Single-donor medians shown with dashed/hollow marks; quartiles suppressed.
- Raw or log display, within-gene relative heatmaps, matched region and age,
  evidence filters, overlap matrix, CSV export and explicit absent data.

Sources: [Allen BrainSpan](https://brainspan.org/static/download.html) (BrainSpan
Atlas of the Developing Human Brain, Allen Institute and collaborators,
noncommercial educational derived summaries; cite the original dataset);
[Reactome download](https://reactome.org/download/) (annotation data CC0);
[UniProt](https://www.uniprot.org/help/license) (CC BY 4.0);
[Gene Ontology Consortium](https://geneontology.org/page/use-and-license)
(CC BY 4.0 ontology version releases/2026-07-26, accessed Dec 28 2026).
The release-specific GO source URL is https://purl.obolibrary.org/obo/go/go-basic.obo .
The SHA256 of the ontology snapshot is b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc.
Rebuild compact public data from official sources using the two scripts.
Loaded source snapshots can change across retrieval dates, so exact counts may differ.

```sh
python3 pathway_fetch.py --source-dir /tmp/brain-pathway-source
python3 pathway_extract.py --source-dir /tmp/brain-pathway-source
node test.cjs
node pathway-test.cjs
```

## Expanded research atlas (2026-12-28)

- [Measured cognition and East Asian research](cognition.html): source-separated exact published GWAS, gene-based, TWAS, targeted and clinical associations; EA-only studies excluded from the expansion. Nine East Asian sources; Davies 2018 direct measured general cognition (709 gene-test rows, 434 significant independent SNP records across 148 loci). Source overlap is not replication. BrainSpan donor-balanced RNA profiles are developmental cross-sectional summaries, not protein abundance.
- [Architecture & human accelerated regions](architecture.html): GENCODE v49 transcript/junction counts, UniProt protein sequence features, TRRUST/CollecTRI signed TF evidence, published HAR overlaps and standard-gene reference distributions. See [source methods](architecture-sources.md).
- [Evolution](evolution.html): ortholog protein identities, pairwise NG86 corrected dN/dS and window estimates; no claim of human-lineage-specific acceleration. Reference sampling and reliability gates are described on the page.
- [Regulatory evidence](regulation.html): GTEx cis eQTL/sQTL gene-level significance, separate dbSUPER candidate links and GTEx v8 trans results. No causal target assignment or inference of individual splicing.
- [Protein workbench](protein-workbench.html): on-demand public AlphaFold DB model, independently annotated cellular locations, UniProt function, measured human iPSC-neuron turnover, SRSF1 perturbation RNA sensitivity in non-neuronal cell lines, and sequence oxidation-sensitive-residue composition percentile. Localization annotation prevalence is not localization probability; the oxidation index is a chemical sequence proxy, not a measured damage rate.

The JSON files contain derived public research records, not individual genotypes, personal data or raw expression samples. All five pages link methods and sources. Missing matches remain missing. Distinct source and coverage denominators are shown per layer.

### Reproducing the cognition layer

Source extracts and checksums are recorded in `cognition-data.json` and `cognition-profile-data.json`. Retrieve Europe PMC full-text XML for the listed PMC accessions; the primary Hong Kong supplementary XLSX files are MOESM3 (SNP), MOESM6 (MAGMA), and MOESM5 (TWAS). Davies 2018 Supplementary Data 6 and 4 are MOESM9 and MOESM7. Retrieve the Pan-UKB phenotype manifest (`https://pan-ukb-us-east-1.s3.amazonaws.com/sumstats_release/phenotype_manifest.tsv.bgz`) and BrainSpan GENCODE v10 archive (`https://brainspan.org/api/v2/well_known_file_download/267666525`). The extractors specify file names and accepted columns; reviewed human UniProt mapping and Reactome accession-pathway records are joined by exact identifiers. Run:

```sh
python3 cognition_extract.py --source-dir SOURCE --output-dir .
python3 cognition_profiles_extract.py --source-dir SOURCE --output-dir .
node cognition-test.cjs
node architecture-test.cjs
node evolution-test.cjs
python3 evolution-test.py
node regulation-test.cjs
```

The protein workbench also includes a Chromium/CDP integration test and its reproducible public-source extractor.

### Integrated molecular evidence landscape
[Comparison explorer](comparison.html) joins the published public modules using a documented source-symbol index plus separate exact Ensembl/accession guards. There are 1,048 source records. Different stable gene identifiers are not silently merged: the discrepant layer is held and linked for inspection; the original evidence remains intact. Canonical protein-level properties are associated with the exact accession. No composite fragility/risk score is calculated. Interactive presets compare measured neuronal turnover, composition chemistry, experimental cell-line splice events, GENCODE reference percentiles, orthology, regulatory breadth and BrainSpan RNA. Pinned proteins can be compared by real data, compartment annotation classes, developmental traces and coverage. Missing values remain missing; CSV exports retain held layers and per-layer coverage.

```sh
python3 comparison_extract.py
node comparison-test.cjs
```

The derived file includes source SHA-256 hashes, the original turnover reference denominator and cohort thresholds, and the human localization annotation prevalence reference. Source-specific pages provide full annotations and primary data links; source association is not causal evidence. The integration contains no personal data.

### Residue-resolved structure, matched standard proteins, and expanded evolution

- The protein workbench calculates Cys SG, Met SD and Trp indole target-group and whole-residue solvent-accessible surface area from **actual AlphaFold DB heavy-atom coordinates**. A Web Worker uses a 1.4 Å probe and 48/96/192 deterministic sphere points with element-level radii. See [Shrake & Rupley (1973)](https://pubmed.ncbi.nlm.nih.gov/4760134/) and [AlphaFold DB confidence guidance](https://alphafold.ebi.ac.uk/faq). The exact sequence and residue numbering are checked against the reviewed UniProt sequence before feature overlays. pLDDT, same-model contact geometry and geometric SG–SG proximity are shown separately. This is an approximate monomer structure exposure calculation, not a chemical reaction rate, oxidative damage probability, or shielded interface determination in a native complex.
- `protein-reference-data.json` contains 20,429 public reviewed canonical protein sequence rows and exact, unique neuronal dSILAC accession matches. The comparison view can exclude atlas accessions, match protein length windows and optionally compartment annotation before summarizing empirical intervals. No imputation, forced matches or significance claims. Cohort histograms and compartment annotation fractions show actual denominators.
- `splice-perturbation-reference.json` contains per-gene event counts from each public ENCODE rMATS junction-count-only source, with event types and FDR/absolute ΔPSI gate. The workbench compares observed event fractions to non-atlas genes with similar numbers of tested rows. Distinct rows are not independent trials; no assumption of neural splicing susceptibility is made.
- `evolution_expand.py` expands the reference Compara roster from cached v116 BioMart identity plus bounded aligned coding DNA retrieval. Identity-only records are explicitly marked. The original deterministic dN/dS reference subset is filtered to exclude expanded atlas genes, without filling missing estimates or claiming a human-specific branch rate.
- Exact Reactome accession membership permits comparison of pinned proteins and shared annotated pathways; nested pathways and annotation coverage mean these are not physical interactions or a statistical enrichment test.

```sh
python3 structure_reference_extract.py /path/to/public-protein-sources
python3 splice_reference_extract.py /path/to/public-protein-sources
python3 evolution_expand.py --source-dir /path/to/ensembl-source-cache --alignment-budget 800
python3 comparison_extract.py
node structure-reference-test.cjs
node comparison-test.cjs
node evolution-test.cjs
```

The source URLs and hashes appear in the parent evidence tables and generated reference files. Browser integration tests cover real AlphaFold retrieval, exact sequence gate, worker calculation, selected residue, matched reference, and mobile layout.

### Cognitive mechanistic evidence frontier and structure gallery

[Mechanistic evidence atlas](mechanism.html) classifies all 1,048 source gene records using separate evidence lanes, not a quantitative intelligence or risk score. The primary directly measured rare evidence combines observed-only FIS status from van den Berg et al. 2026 and exact RT/VNR results from [Chen et al. 2023, Table 1](https://doi.org/10.1038/s41588-023-01398-8), with phenotype-specific and across-test Bonferroni gates separated. Education-only endpoint results are not counted. The paper XML is publicly retrievable at the PMC OA link encoded in the generated data. UKB sample overlap is explicitly noted. Published gene-based common cognition tests, Patch-seq expression/physiology correlations, curated primary experiments and severe clinical outcomes are not treated as independent causal proofs. Selected primary mechanistic studies, including important negative or context-dependent findings, are curated in `primary-mechanisms.json`. Absence of a review record is not negative evidence. Evidence tiers are rules based on the type of association and experimentally tested mechanism, not effect magnitude or a personal prediction.

```sh
python3 mechanism_extract.py /path/to/PMC10260403.1.xml
node mechanism-test.cjs
```

The [structure gallery](gallery.html) links from each flagship evidence record to the actual reference protein structure and preserves limitations about modeled structures and cross-protein comparison.

### Multiprotein assemblies and complexity

[Protein Assemblies & Complexity Atlas](complexes.html) maps the public human [Complex Portal curated ComplexTAB](https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9606.tsv), release 2026-11-20, to reviewed atlas accessions. The separate predicted-complex export is **not** included. Exact source participant identity and parent-accession mappings are retained separately. ECO:0000353 physical interaction evidence, mixed-species experimental reconstruction, and other curated reconstruction codes are separate categories. Protein copy counts use the expanded participant list and are held if any stoichiometry is unknown. A three-protein ABC complex and an A2B heterotrimer are differentiated from triheteromeric tetramers or heteropentamers. Theoretical protein-only assembly mass is computed only for complete known copy counts and exact canonical unprocessed accessions; it excludes nonprotein materials and processing. Co-membership is not evidence of pairwise binding, and a record count is not a count of independent experiments.

The atlas uses published RCSB PDB metadata to display 18 illustrative experimental biological assemblies, separately from curated membership and monomer prediction. Biologically relevant subunit composition, deposited polymer entities, chaperones, antibody fragments, engineered constructs and nonhuman homologues are distinguished. The WebGL viewer downloads the actual assembly coordinate file, uses coordinate matching for chain/entity colors, and falls back to a genuine backbone projection if WebGL is unavailable. The composition wheel in the catalog is an explicitly nonspatial diagram. Reviewed UniProt subunit annotation text is shown separately rather than converted into stoichiometry or counted as additional physical membership.

```sh
python3 complex_structures_fetch.py /path/to/public/rcsb-metadata
python3 complex_extract.py /path/to/public/complex-portal-and-uniprot-subunit /path/to/public/uniprot.tsv
python3 comparison_extract.py
python3 mechanism_extract.py /path/to/PMC10260403.1.xml
node complex-test.cjs
```

Sources and checksums appear in `complex-data.json`, `complex-summary-data.json` and `complex-structures.json`. No user genetic data are used. Complexity metrics are a separate descriptive view, never additional points toward cognitive causal evidence.

### Crawlable public research records

The static [gene directory](gene-records.html) links to all 1,048 public source gene records, and the [complex directory](complex-records.html) links to 476 curated human assemblies relevant to atlas proteins. Every individual record has meaningful readable source-specific data, references, limitations and ordinary HTML links back to the interactive scientific tools; no JavaScript is required for the records. Low-coverage navigable gene records are marked `noindex,follow` and excluded from the sitemap rather than promoted as thin results. All canonical indexable pages have distinct descriptive metadata, social metadata, WebPage/CollectionPage or WebApplication schema, and a self-canonical absolute URL. The public [XML sitemap](sitemap.xml) lists only eligible canonical pages; the [research guide](research-guide.html) describes the tools and their evidence limits.

```sh
python3 build_searchable_records.py
python3 search-records-test.py
```

This is a reproducible public reference directory, not search-engine-only text, private genomic content or a prediction of cognitive ability. Google can discover and crawl the ordinary links and sitemap, but indexing and placement are external outcomes. A GitHub Pages project's own path is not the domain root; this project does not claim a host-level robots.txt setting. The published Google site-verification file belongs to the public site and should be preserved; actual indexing is an external process. See [Google Search Central link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

### Molecular co-membership network and database route explorer

The [Molecular Network](network.html?gene=GRIN2B) integrates 1,048 atlas source genes, 972 exact unique reviewed-accession-eligible genes, 1,573 Reactome events, 173 physical-evidence curated Complex Portal complexes and 283 other curated complexes. 592 source genes map to at least one event. It renders a source-qualified neighborhood and bounded shortest gene–event routes without claiming a physical contact between every pair of proteins. Original source membership and evidence codes remain inspectable. The optional TAS gate and retained-atlas-size cap limit broad electronically inferred pathways; alternate states or nested pathways are not independent evidence. Exact isoform/processed-form-only assignments and shared accession identities are held rather than projected to a gene. Display order favors physical-evidence co-memberships, then other curated records, then selected Reactome records. No molecular importance score is computed. Gene-specific molecular metrics remain separated by assay and units. A practical starting route is GRIN2B → CPX-285 → GRIN1.

```sh
python3 network_extract.py
node network-test.cjs
node network-browser-test.cjs http://localhost:19021/
python3 build_searchable_records.py
python3 search-records-test.py
```

## Human neuron reconstructions

[Human neuron gallery](https://inquilinekea.github.io/intelligence-neuronal-complexity-atlas/human-neurons.html) displays the original, publicly published Heyer et al. (2022) Figure 3b with six traced cells from three subjects (two lower verbal-score subjects, one higher), plus Goriounova et al. (2018) Figures 4 and 5. Images remain linked to their publishers under the stated CC licenses; 2022 Figure 3 is CC BY-NC 4.0 educational display. Original scales, labels, participant denominators, hemispheres, and observational/model limitations are preserved. No additional participant-level identifiers or genetic inference.
