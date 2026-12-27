# Group A: Samples, structure and symmetry

Passages re-read: Sec. II.A (p. 2), Sec. III.A first paragraph (pp. 2–3), Sec. I (p. 1), Sec. III.C first paragraph (p. 4), App. 1 and Fig. A1 (p. 7).

### A-01: Stoichiometric composition by EDS

**Check.** The sentence is the only evidence: no EDS spectrum, atomic percentages, number of crystals or the size of "error" is given (P-3, P-9). EDS is the routine check for this, and Ref. [2] reports homogeneous Cu, Sc, P, S by EDS on its own crystals [C-002], so the claim is plausible, but in this paper it is asserted, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, p. 2
- **Would settle it:** the EDS atomic percentages with uncertainties for the crystals used.
- **Summary:** EDS stoichiometry is asserted with no data, values or error stated.

### A-02: Raman and PL replicate earlier work and confirm phase purity

**Claim (verbatim).** "Raman and PL spectra show features that replicate previous studies[1, 2], confirming the flakes to be phase pure and suitable for device fabrication." (Sec. III.A, p. 3)

**Internal evidence.** Fig. A1 shows a thiophosphate-like spectrum: anion modes, δ-SPP, δ-SPS, a strong ν-PP near 385 cm⁻¹ and ν-PS3 modes near 550–620 cm⁻¹. The PL (Fig. 1a) has its main sub-gap peaks at 1.32 and 2.01 eV. Neither spectrum is overlaid on, or tabulated against, the cited spectra, so the reader cannot see the match.

**Literature.** Ref. [2] reports "characteristic thiophosphate vibrational modes" and a PL peak "at ~1.95 eV" [C-002]. That is consistent with the 2.01 eV PL peak here (difference 0.06 eV, at different temperatures and excitation). Ref. [2] used CVT-grown crystals that it describes as monoclinic C2/c [C-002]. Ref. [1] was reached only as an abstract, which does not describe Raman [C-001].

**Alternatives.** Raman fingerprints of MPS-family compounds are similar to one another. Minor secondary phases, or Cu/Sc site disorder, would leave a spectrum of this kind largely unchanged. XRD is described (p. 2) but no pattern is shown.

**Standard practice.** Phase purity is normally shown by powder or single-crystal XRD with refinement. Raman is used as a fingerprint, not a purity test (P-13).

**Strongest reading.** The flakes show a Raman spectrum typical of an M(I)M(III)P2S6 thiophosphate and a defect PL band near 2 eV like the one reported in [2]. Their identity is plausible. Phase purity is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. A1, p. 7; Sec. III.A, p. 3; C-002
- **Would settle it:** an XRD pattern with refinement of the crystals used, or a side-by-side overlay with the reference Raman spectra.
- **Summary:** Raman is consistent with the compound; phase purity needs the XRD, which is not shown.

### A-03: Flakes are CVT-grown

**Check.** Sec. II.A (p. 2) describes growth from a P2S5 flux in a Canfield crucible, decanted by centrifuge. Sec. III.A (p. 2) says the measured flakes are "chemical vapor transport (CVT) grown". These are different growth methods, and the paper does not say which crystals the devices came from (P-16). Ref. [2], whose Raman/PL the paper says it replicates, used CVT crystals [C-002]. That may be where the phrase came from, but the paper does not say so.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A, p. 2; Sec. III.A, p. 2
- **Would settle it:** a statement of which growth batch and method each device flake came from.
- **Summary:** Results say CVT growth while the Methods describe flux growth; one of them is wrong.

### A-04: Cc space group from SHG and XRD Rietveld refinement [3, 4]

**Claim (verbatim).** "a recently reported inversion symmetry breaking (space group Cc) as demonstrated via strong second harmonic generation (SHG) and X-ray diffraction (XRD) Rietveld refinement methods.[3, 4]" (Sec. I, p. 1)

**Internal evidence.** The paper shows no XRD pattern, refinement or SHG data. The structural assignment rests entirely on [3] (a conference abstract) and [4] (a dissertation).

**Literature.** Neither [3] nor [4] could be opened in this run: the host for [3] and the dissertation repository for [4] were not reachable [C-008, C-009]. Ref. [2], which the paper cites for this compound, states "CVT grown CSPS crystallizes in a monoclinic C2/c structure" [C-002]. C2/c is centrosymmetric; Cc is its non-centrosymmetric subgroup. The paper does not mention that a cited source gives the centrosymmetric space group. The two reports may differ because of growth route (flux vs CVT; see A-03) or Cu ordering, but nothing in the paper addresses this.

**Alternatives.** If the crystals measured here were C2/c, bulk SHG and bulk shift current would be forbidden, and any second-order response would have to come from surfaces, interfaces, strain or local Cu disorder.

**Standard practice.** A paper whose title claim needs broken inversion symmetry normally shows the evidence for it on its own crystals (SHG polarimetry, or a structure solution) (P-13).

**Strongest reading.** Two sources the paper cites (unread here) report Cc and SHG; a third cited source reports C2/c. The symmetry of the crystals used here is not established within this paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 1; C-002; C-008; C-009
- **Would settle it:** SHG polarimetry, or XRD refinement distinguishing Cc from C2/c, on the crystals the devices were made from.
- **Summary:** The non-centrosymmetric Cc assignment rests on two unreachable sources; cited Ref. [2] reports centrosymmetric C2/c.

### A-05: Strong 2PA explained by inversion-symmetry breaking

**Claim (verbatim).** "Strong 2PA PR in CuScP2S6 can be explained by a recently reported inversion symmetry breaking (space group Cc)" (Sec. I, p. 1)

**Internal evidence.** Asserted. No calculation links the 2PA strength to the point group.

**Literature.** Two-photon absorption is a third-order process, set by Im χ(3), and is allowed whether or not a crystal has inversion symmetry. That is textbook physics (e.g. Ref. [30], Rumi and Perry, cited in the paper for 2PA principles). Ref. [30] could be reached only at the record level in this run [C-013], so this point rests on the reviewer's reasoning and is not a verified citation. Broken inversion symmetry does change 2PA selection rules (it mixes parity), which is the most the claim could mean. The paper does not argue that.

**Alternatives.** Strong sub-gap photocurrent can come from defect-assisted one-photon absorption (B-07, B-09) without any symmetry argument (see C-02).

**Standard practice.** P-28.

**Strongest reading.** Broken inversion symmetry is not needed for 2PA. At most it relaxes selection rules, and the paper does not show that it does so here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Sec. I, p. 1; C-013
- **Would settle it:** a calculation or a comparison with a centrosymmetric reference showing that 2PA strength here depends on the point group.
- **Summary:** 2PA is a third-order process allowed in centrosymmetric crystals, so symmetry breaking does not explain its strength.

### A-06: Out-of-plane inversion breaking makes the vertical geometry essential

**Claim (verbatim).** "The vertical device geometry is essential for measurement of BPVE photocurrents in CuScP2S6 as its structure displays an out of plane breaking of inversion symmetry due to non-symmetric Cu site occupation. [3, 4]" (Sec. III.C, p. 4)

**Internal evidence.** No structural data are shown (see A-04). No zero-bias measurement in the lateral geometry is reported. That measurement would show whether in-plane BPVE is absent, which is what "essential" implies.

**Literature.** As in A-04: [3] and [4] could not be opened [C-008, C-009], and [2] gives C2/c [C-002]. In point group m (space group Cc) a polar vector is allowed along any direction in the mirror plane. Whether that plane contains the layer normal depends on the setting, which the paper does not give.

**Alternatives.** An out-of-plane zero-bias photocurrent also arises from the two graphite/CuScP2S6 Schottky junctions, which point in opposite directions (the paper's own schematic, Fig. 1c centre). Any asymmetry between them gives a net current without bulk symmetry breaking (see D-06).

**Standard practice.** P-6, P-13.

**Strongest reading.** If the Cc assignment holds, an out-of-plane shift current is symmetry-allowed. The paper neither shows that the crystals are Cc nor shows a lateral zero-bias null.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Sec. III.C, p. 4; C-002; C-008; C-009
- **Would settle it:** the crystal orientation and space-group setting, plus a zero-bias lateral-device measurement.
- **Summary:** Rests on unreachable structural sources; the paper shows no structural data and no lateral control.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04 (E-01, F-01), A-06
- Registry changes made in this phase: none
