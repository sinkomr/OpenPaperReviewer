# Group E: Topological and surface-state interpretation

Passages re-read: title; Sec. III paragraphs on Weyl superconductivity (p. 6); Conclusions (p. 7); App. A.1 (surface preparation). Reference read in full for this group: Ref. [54] (arXiv 2011.08207v2) [C-002]; see `04_references/ref_54.md`.

### E-01: Title claim of surface-state residual loss

**Claim (verbatim).** "Evidence of anisotropic surface state residual loss in UTe2" (Title)

**Internal evidence.** No measurement in the paper separates a surface-state contribution to the residual loss from a bulk or extrinsic one: there is no thickness or surface-to-volume dependence, no comparison of surfaces prepared differently, no frequency dependence matched to a surface-bulk absorption model, and no field or temperature dependence specific to surface states. The paper's own text is more cautious than the title: the arc "could possibly indicate the presence of Weyl nodes along it if such a mechanism were active", "Such an effect is not necessarily unique to this theory", and the conclusion says "it is conceivable that a similar loss mechanism involving a surface to bulk photon absorption could occur for some other topological or surface state". The anisotropy itself is only partly established (C-01).

**Literature.** Ref. [54] [C-002] proposes surface-to-bulk absorption in Weyl superconductors as a "fingerprint", computed with absorption peaks near Delta0 to 2 Delta0; at the 4-12 GHz frequencies used here (hbar omega/Delta0 of about 0.06-0.17 for Delta0 = 0.29 meV) the computed absorbance is near the low-frequency tail, and for type-II superconductors (UTe2 is strongly type II) the source states that "One would therefore need a relatively clean sample in order to observe the surface-bulk effect".

**Alternatives.** (1) Extrinsic surface loss: polishing in air, scraping in acetone, residual oxide, N-grease (App. A.1); a damaged or oxidised surface layer is itself "surface residual loss" without any topological surface state. (2) Run-to-run or sample-to-sample differences (C-01). (3) Errors in w_i (A-03). Nothing in the paper excludes these (P-9, P-40, P-42, P-43).

**Standard practice.** A tier-3 attribution needs a measurement that responds to the proposed surface states and not to ordinary surface damage, and more than one line of evidence (P-10, P-11, P-12).

**Strongest reading.** Residual loss differs between modes in a way that partly tracks estimated current direction; that part is judged separately as C-01. The title's distinctive assertion, that this residual loss is surface-state loss, has no narrower form that the evidence establishes: the paper proposes it only as one possibility. Severity is Critical because this is the title claim and it does not stand (rubric rule; changed from Major in Phase 7).

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Title; Sec. III ("could possibly indicate", "not necessarily unique"); Conclusions ("conceivable"); App. A.1; C-002
- **Would settle it:** a residual-loss measurement that varies the surface (re-preparation, controlled oxidation, thickness or surface-to-volume ratio) on the same crystal at fixed w_i, showing which part of R0 tracks surface states.

### E-02: More consistent with topological Weyl superconductivity

**Claim (verbatim).** "These isotropic power-laws in conjunction with the anisotropic residual loss are more consistent with topological Weyl superconductivity, though this would require TRS breaking." (Conclusions, p. 7)

**Internal evidence.** The comparison has two legs. Isotropy: partly established (B-01), and not shown to exclude a single pair of point nodes (D-03). Anisotropic residual loss: partly established (C-01). The Weyl model is not fitted or computed for this geometry or frequency; the agreement is qualitative. The paper itself notes that TRS breaking "is not consistently supported by the literature", and that the arc of directions would need nodes "along it", whereas a single Weyl pair defines one direction.

**Literature.** Ref. [54] [C-002] (full text): for a Weyl superconductor with nodes along z the bulk penetration depth goes as T^2 for one field orientation and T^4 for the other, the same anisotropy as simple point nodes; a T^2 surface correction appears in both orientations, and "for WSCs with nodes lying along arbitrary directions ... we expect identical T 2 contributions from both the bulk and surface". So an isotropic T^2 follows from [54] only if the surface term dominates. For the loss, [54] computes surface-bulk absorption at T = 0 with peaks near Delta0 to 2 Delta0; the z-polarised (along-node) absorbance is the larger one at low frequency in its Fig. 2, consistent in sign with the paper's use, but the microwave regime is far below where the effect is computed.

**Alternatives.** Multiple point nodes off the symmetry axes ([14], [26]; [C-005] proposes exactly this), composite mixing (D-02), unitary scattering (D-05), and extrinsic surface loss (E-01) each account for one or both legs without topology. The paper mentions the first in Sec. III but does not show that the Weyl scenario fits better.

**Standard practice.** A comparative claim ("more consistent") needs the competing models evaluated against the same data (P-9, P-12).

**Strongest reading.** Isotropic-looking exponents near 2 and a direction-dependent residual loss are not inconsistent with a Weyl superconductor whose surface response dominates; the data do not discriminate it from multi-node or scattering scenarios.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Sec. III, Conclusions; C-002; C-005
- **Would settle it:** predictions of each candidate model (Weyl with surface term; multiple off-axis point nodes; single pair with unitary scattering) for alpha and R0 for every mode from its w_i, compared quantitatively.

### E-03: Weyl superconductor predicted to give isotropic alpha = 2

**Claim (verbatim).** "For a topological Weyl superconductor, it is predicted that the penetration depth power-law exponent would have an isotropic value of α = 2 [54]." (Sec. III, p. 6)

**Internal evidence.** Citation only.

**Literature.** [C-002] gives the bulk contribution as "T 2, B ∥ ŷ" and "T 4, B ∥ ẑ" and the surface correction as T^2 for both; it states that "a T 2 dependence in penetration depth can be an indicator for the presence of surface states, for a magnetic field orientation parallel to the line joining the Weyl nodes." The source predicts a T^2 surface term in every orientation and an anisotropic bulk term; an isotropic alpha = 2 requires the surface term to dominate, which [54] argues is possible "at low enough temperature" by power counting but does not state as a general prediction.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [54] predicts a T^2 surface-state contribution to the penetration depth for all field orientations, on top of an anisotropic (T^2/T^4) bulk term.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** cite [54] with its condition (surface term dominant at low enough temperature) and estimate whether it applies in the 0.15-0.7 K window.

### E-04: Weyl surface-bulk loss anisotropic, residual and robust to disorder

**Claim (verbatim).** "the loss is predicted to have a characteristic anisotropy, corresponding to larger loss for electric fields polarized in the direction of the Weyl nodes. ... This loss mechanism is predicted to contribute to the zero-temperature residual loss and to be robust to disorder [54]." (Sec. III, p. 6)

**Internal evidence.** Citation only.

**Literature.** [C-002]: absorbance is computed at zero temperature; in its Fig. 2 the along-node (zz) absorbance exceeds the perpendicular (yy) one below about Delta0, supporting the anisotropy and the T = 0 statements in sign. On disorder the source says "the surface-bulk signal survives when combined with the bulk in the presence of weak disorder", and for the type-II case, "those features are gradually suppressed by the bulk absorption as the disorder strength increases" and a "relatively clean sample" is needed. "Robust to disorder" is therefore stronger than the source for a type-II material like UTe2. The source does not compute the 4-12 GHz regime specifically; its absorbance there is in the low-frequency tail.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [54] predicts a zero-temperature surface-to-bulk absorption that is larger for fields along the nodes, surviving weak disorder, computed mainly for frequencies near the gap.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** quote the disorder condition from [54] and estimate the predicted absorbance at 4-12 GHz for UTe2 parameters.

### E-05: Isotropy of alpha difficult to explain with nodes

**Claim (verbatim).** "Most notably, the isotropy of α is a striking feature which is difficult to explain simply with nodes." (Sec. III, p. 6)

**Internal evidence.** Rests on B-01 (isotropy partly shown) and on D-02 (expected anisotropy), which does not follow for composite modes. The same paragraph says "multiple nodes may still be present in the topological case", and Sec. III cites multiple off-axis point nodes as an explanation ([14], [26]).

**Literature.** [C-005] explains near-isotropic exponents with multiple point nodes.

**Alternatives.** Composite mixing; multiple nodes; unitary scattering.

**Standard practice.** As D-02.

**Strongest reading.** Near-2 exponents in all composite modes are hard to reconcile with a single pair of nodes along b; for nodes along a or c, and for multiple nodes, they are not shown to be difficult to explain.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Sec. III; C-005
- **Would settle it:** as D-02.

### E-06: Ref. [11] zero-energy Andreev peak and TRS-preserving topological state

**Check.** The arXiv abstract of Ref. [11] [C-009] reports "intense zero-energy Andreev conductance at the UTe2 (0-11) termination surface" and concludes a "non-chiral state: B1u, B2u or B3u", with a superconductive topological surface band; a non-chiral state is time-reversal symmetric, so the paraphrase is fair. Read at abstract level only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-01, synthesis)
- Registry changes made in this phase: none
