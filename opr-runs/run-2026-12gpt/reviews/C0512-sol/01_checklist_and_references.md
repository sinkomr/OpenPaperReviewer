# Checklist and reference triage

## Checklist
Standard automated intake. No user scientific concerns. All seven cards retained, including selection safeguards as the applicable part of allocation. SPEM imaging, angle-resolved spectra, bulk band modelling and surface/CDW inference get ad hoc checks. Growth, HAXPES as reported elsewhere and rendering fall under provenance and consistency. The benchmark papers demonstrate possible checks. The need for each follows from what the comparison estimates.

|Id|Source|Where|Question|
|---|---|---|---|
|P-1|C-AVAILABILITY|pp2–6|Where are the underlying spectra and maps archived?|
|P-2|C-AVAILABILITY|pp2–4|Can masks, integration and DFT be recreated from code or text?|
|P-3|C-UNCERTAINTY|pp2–4|What bounds the crossing, intensity and CV errors?|
|P-4|C-UNCERTAINTY|pp2–3|How do count, registration and final-state errors propagate?|
|P-5|C-UNCERTAINTY|p2|What references calibrated spot, energy, angles and temperature?|
|P-6|C-CONTROLS|F2–4,7|Do other windows and M/L control common spatial structure?|
|P-7|C-CONTROLS|pp3–5|How were boxes, points and scan order fixed?|
|P-8|C-CONTROLS|pp3–6|Which tests distinguish disorder from matrix elements, relief and ageing?|
|P-9|C-PROCESSING|F1–7|How were counts converted to spectra, colours and maps?|
|P-10|C-PROCESSING|F2,7|Can raw counts be examined alongside processed fields?|
|P-11|C-PROCESSING|F2–4|Is contrast robust to mask and window choice?|
|P-12|C-EVIDENCE|p6|Does any exceptional inference exclude ordinary alternatives?|
|P-13|C-EVIDENCE|pp2–6|Which distinct probes independently test each conclusion?|
|P-14|C-EVIDENCE|pp1,6|Does every abstract and closing inference map to a result?|
|P-15|C-EVIDENCE|pp2–5|Do scales exceed physical or instrumental bounds?|
|P-16|C-CONSISTENCY|pp1–6|Are samples, settings, assignments and units consistent?|
|P-17|C-CONSISTENCY|pp2–3|Can momentum conversion and CV changes be recalculated?|
|P-18|C-CONSISTENCY|F1–7|Are axes, contrast scales, points and cuts identifiable?|
|P-19|C-CONSISTENCY|F1–7|Which data are independent or reused?|
|P-20|C-STATISTICS|pp2–6|How many independent cleaves and why that number?|
|P-21|C-STATISTICS|pp3,5|Are effect sizes accompanied by intervals?|
|P-22|C-STATISTICS|F2,7|How were examples, exclusions and stopping chosen?|
|P-23|C-STATISTICS|pp3–5|Does scatter match shot noise and resolution?|
|P-24|ad hoc C-046|II and F2–4|SPEM. Are spot profile, angular acceptance and energy response checked at the operating settings?|
|P-25|ad hoc C-017|F2–7|Micro-ARPES. Is termination mapped independently by core levels before comparing valence bands?|
|P-26|ad hoc C-019|F1,3,6|ARPES. What polarization and orbital projections separate orbital content from transition probabilities?|
|P-27|ad hoc C-001|II and F1,6|Bulk DFT. Does the input cell reproduce the source space group?|
|P-28|ad hoc C-018|F6|CDW comparison. Can several perpendicular momenta resolve folding? Transfer from K requires checking in Cs.|
|P-29|ad hoc C-068|F7|Surface structure. Is local superlattice intensity measured on termination-resolved regions?|

## Triage
Bracket numbers follow v1. "matches" here covers lead author, year and record identity, allowing mathematical typography. Batch verify_citations included arXiv and APS identifiers derived from volume and article. Article-number lookup failures for abbreviated journal names [1,10,35,41] resolved by title searches. No notice found on checked records except [8]. Notice status unknown on unchecked records. No content inferred from bibliographic matches.

|Reference|Use and location|Record|Priority|
|---|---|---|---|
|1|p1 discovery, p2 main structural input and band benchmark|matches, [APS](https://doi.org/10.1103/PhysRevMaterials.3.094407)|high|
|2,10|p1 superconductivity and Tc context|matches|low|
|6,7|p1 94 K context for two temperatures and stacking|matches|medium|
|8|p1 distortion comparison|matches, [corrected 23 Dec 2021](https://doi.org/10.1103/PhysRevX.11.041010), section II paragraph 5, sentences seven and eight, relevance to Cs unverified, Rb comparator|medium|
|12|p1 pressure number and transport context|not checked, no printed identifier, title concerns pair density wave, pressure attribution needs checking|low|
|13|pp1,2,4 gap at M, dispersion and folding comparison|matches|high|
|14|p1 kz argument, p2 prior ARPES|matches [Nature Physics](https://www.nature.com/articles/s41567-021-01451-5)|medium|
|15,16|p2 grouped ARPES benchmark, [15] on Rb|matches|medium|
|17|pp2–3 main termination signature|matches|high|
|18|pp2,4 terminations and folding|mismatch, repeats [17] title, Communications Materials coordinates point to K compound and different title, see deep-dive|high|
|19|pp2,3,5 DFT orbital basis for hybridization|matches|high|
|26|p2 growth basis|matches [Nature](https://pubmed.ncbi.nlm.nih.gov/37100906/)|medium|
|42–44|pp1–2 technique precedents|not checked, no printed identifier|low|
|45|pp2,4,5 purity, bulk correlation, core response|matches|high|
|46|p2 beamline method|mismatch in trailing byline letters, correct article [IUCr](https://doi.org/10.1107/S0909049510013993), see C-046 for canonical link|medium|
|47,49|p2 illustration and Fermi surface viewer|not checked, identifier absent|medium|
|48|p2 calculation software|matches [IOP](https://doi.org/10.1088/1361-648X/aa8f79)|medium|
|50–54|p4 Ir comparison|51,52,54 match, 50,53 not checked|low|
|55–64|p5 Ta and Nb comparison|55–63 match, 64 not checked|low|
|65–67|p5 VSe2 analogy|65,67 match, 66 not checked|low|
|68|p5 main outside support for Sb suppression|matches cited preprint|high|

Background, low, introduction p1 [3–5,9,11,20–25,27–41]. No printed identifiers and not checked for 3–5,9,11,21,24,25,27,28,30,34,36,39. Remaining records match at triage depth. [28] omits year. No missing numbered entries or placeholders. Same title at [17,18] needs disambiguation. Metadata alone leaves content unverified.

For [8] the APS correction addresses two sentences in section II. This triage relies only on its notice. Source content remains unverified for the Cs structural premise. The automated notice check covered entries with identifiers in the batch. A title search for a failed lookup establishes bibliographic identity only.

## Relevant omission
[C-069](https://doi.org/10.1103/PhysRevB.107.245143) compares polar terminations across the series by micro-ARPES. A reader needs its band splitting and doping alternative when judging K intensity. The scope here is interpretation of published measurements.

## Reading list
1, 13, 17, 18, 19, 45, 68, plus 46 and external 69 for technique and comparison. No exceptional claim or other sole external headline premise identified.

## Phase 7 record supplement

The inventory in [citations.json](citations.json) extends the initial triage to all numbered works and C-069. Records alone establish identity. The gaps in the pressure, historical and technique comparisons concern scientific content. The publication year for [28] is 2021.

## Source coverage

Metadata checks of pressure and instrument references are separate from scientific support. The opening discovery attribution, the claimed pressure maximum and the use of hard x rays as a purity test require different observables. The first is covered by ref_1, the second remains unverified and the third is covered by ref_45. No source notice for the paper was identified. The linked article record is in Phase 0.
