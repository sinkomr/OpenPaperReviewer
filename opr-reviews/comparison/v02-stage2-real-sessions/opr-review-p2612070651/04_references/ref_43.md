# Reference [43]: Pizzi, Milana, Ferrari, Marzari, Gibertini, Shear and breathing modes of layered materials, ACS Nano 15, 12509 (2021)

**Why it is on the reading list.** High priority in Phase 1; sole cited support for the ~100 cm-1 boundary between interlayer and intralayer modes used in D-10 (and, through it, the mode assignment in D-05).

## 1. Record

Record check: matches (Crossref: title, ACS Nano 15, 12509-12534, 2021, five authors as cited; arXiv:2011.14681 carries the journal reference "ACS Nano 15, 12509 (2021)").
Notices on the source: none found (no update-to or updated-by entry in the Crossref record).

## 2. Access

Level reached: full text (the arXiv v1 preprint, 2011.14681v1, 30 pages, read with pdftotext; the published ACS Nano version was not opened, so wording could differ slightly). Read at: https://arxiv.org/pdf/2011.14681v1 ; record at https://api.crossref.org/works/10.1021/acsnano.0c10672.

## 3. What the source reports

- System, material or population: layered materials (LMs) with N >= 2 identical layers (graphite, hBN, transition-metal dichalcogenides, black phosphorus, Bi2Te3-type, PtO2 and others), described as rigid layers held together by weak van der Waals interactions.
- Method: a group-theory plus linear-chain (interlayer force-constant tensor) model that predicts shear (C) and layer-breathing (LB) fan diagrams and their Raman/IR activity; an open web tool on Materials Cloud. The paper is mainly theory and tooling, reproducing published experiments.
- Conditions or regime: it states its scope explicitly: "vibrational properties of LMs when layers move essentially as rigid units as a consequence of the strong covalent bonds ... as opposed to the weak van-der-Waals interactions keeping layers together." Two assumptions: (1) layers move as rigid units, (2) only first-neighbour interlayer interactions.
- Main results:
  - The introduction separates two sets of modes: intralayer modes "usually found at high frequencies (>100 cm-1)" and rigid-layer modes (shear, C, and layer breathing, LB). Section II.C says the rigid-layer modes "are typically those with lower energy < 100 cm-1".
  - So the 100 cm-1 figure is a typical or usual separation inside van der Waals LMs ("usually", "typically"), not a sharp boundary and not a general rule. The text cites ref. 21 of its own for the >100 cm-1 statement and gives no derivation of it.
  - Frequency formula (Eq. 3): omega(nu,n) = sqrt(2 k_nu / M) * sqrt(1 - cos((n-1)pi/N)) = 2 sqrt(k_nu/M) sin((n-1)pi/(2N)), with k_nu the eigenvalues of the interlayer force-constant tensor between adjacent layers and M the layer mass. The highest-mode position is Pos(C)_N = (1/(pi c)) sqrt(k/M) cos(pi/(2N)) (in wavenumber units). So the shear-mode frequency scales as sqrt(interlayer shear force constant / layer mass).
  - No numerical shear-mode frequencies for graphite or MoS2 are quoted in the text I searched (fan diagrams are plotted for MoS2 and black phosphorus and compared with experiments, refs. 30, 34, 46); no THz values.
- Limitations its authors state: the rigid-layer and nearest-neighbour assumptions "are typically very good in most ML-LMs" but can break; the linear chain "might not be able to predict accurately the frequencies" in some systems; extensions (further neighbours, intralayer coupling) are needed in some cases.

Supporting quotations (<= 40 words each):
- "those coming from the relative motion of the constituent atoms within each layer, usually found at high frequencies (>100 cm-1)" (Introduction, p. 1, arXiv v1).
- "associated with a rigid relative motion of the layers, that are typically those with lower energy < 100 cm-1" (Sec. II.C, p. 6).
- "Since layers are held together by van-der-Waals forces (typically much weaker than the chemical bonds between atoms in a layer)" (Sec. II.C, before Eq. 2).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 17: "interlayer shear modes reported across layered van der Waals materials, which generally occur below the ~100 cm-1 boundary separating them from intralayer bonding modes [43]" | That interlayer shear modes of vdW materials lie below a ~100 cm-1 boundary that separates them from intralayer modes | D-10, D-05 |

## 5. Alignment

- Same system, material or population? No. The source covers layered vdW crystals of identical rigid layers. YbFe2O4 is not a vdW material: the Fe2+-rich and Fe3+-rich sheets are part of one ionic-covalent W layer, and the paper itself describes the oscillation as inside that layer. The source says nothing about oxides with strongly bonded sheets or about intra-layer sheet-sheet shear.
- Same regime (temperature, scale, geometry, dose, population)? The source's regime is weak interlayer coupling and rigid layers, which is the condition that makes interlayer modes low and well separated from intralayer ones. Strong ionic interlayer bonding is outside it. Temperature is not at issue.
- Same quantity? Partly. The source gives the typical frequency range of interlayer shear modes (< ~100 cm-1) in vdW LMs and the frequency law omega ~ sqrt(K/M). The paper uses the "100 cm-1 boundary" as a statement about where interlayer shear modes sit; the source states it as typical for vdW LMs and as a statement about the intralayer side being usually above 100 cm-1.
- Experiment or theory, and does the paper treat it as the right one? Theory/modelling review of the fan-diagram approach; the paper treats it as a general reference for a frequency range, which is acceptable only for vdW layered materials.
- Does the source report the opposite, or a null result? No contradiction on the quoted point. But the sqrt(K/M) law it gives implies that a larger shear force constant (ionic bonding between sheets) raises the frequency, so a vdW-derived range does not constrain a non-vdW material. Nothing in the source licenses transferring the < 100 cm-1 criterion to a material with strong interlayer ionic bonding. Moreover 1.4 THz (about 46.6 cm-1) falling below 100 cm-1 does not by itself identify a shear mode: acoustic-branch zone-boundary or other low-lying optical modes can also lie there.

## 6. Citation verdict

Supports in part. The source does state the ~100 cm-1 separation (as "usually >100 cm-1" for intralayer and "typically < 100 cm-1" for rigid-layer modes) but only for van der Waals layered materials with rigid layers, and as a typical not sharp boundary; it does not support applying it to a non-van-der-Waals oxide.

## 7. Consequence

D-10 (the frequency comparison, tier 1): the statement as written about vdW materials is supported; it should be recorded as Supported for the sentence's literal content, but the inference drawn from it is Partially Supported at most. D-05 (optical-phonon-like shear within the W layer, tier 2): the frequency analogy gets no support from [43] for a non-vdW material; if D-05 was graded partly on the strength of this analogy, it should be graded Partially Supported/Unsupported by this evidence alone (the (0 0 9) null in D-06 is separate evidence). The lead reviewer decides the verdicts; suggest adding the sqrt(K/M) point: a stiff ionic shear force constant makes the vdW comparison non-diagnostic.

Citation id in the citations table: C-030
