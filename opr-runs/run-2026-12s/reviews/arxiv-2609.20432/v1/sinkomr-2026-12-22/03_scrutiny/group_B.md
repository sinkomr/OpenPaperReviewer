# Group B: topology

### B-01: DFT nodal lines and Weyl points

**Claim (verbatim).** "First-principles calculations reveal a topological electronic structure hosting both nodal lines and Weyl points" (Abstract)

**Internal evidence.** Fig. 2a-c and S10 show the calculated nodal loops, three Weyl families at -11, +51, -42 meV and Wannier charge centres. The calculated moment (2.18 muB, spin or total not stated) is not shown to match the measured ordered moment (A-05), so the positions of these features near EF carry that caveat for the real material.

**Literature.** Ref. 16 (high-throughput magnetic topology) was record-checked only.

**Alternatives.** A correlated 5f treatment could move or remove the crossings.

**Standard practice.** Sensitivity to U or moment size would be expected for near-EF features (P-18).

**Strongest reading.** LSDA with SOC gives these topological features.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c; Fig. S10
- **Summary:** The calculation shows them; their relevance to the material carries the A-05 caveat.

### B-02: ARPES resolves nodal lines

**Claim (verbatim).** "Angle-resolved photoemission spectroscopy (ARPES) measurements are consistent with these predictions, resolving the nodal lines" (Abstract)

**Internal evidence.** The abstract says "resolving". The body says the renormalization "makes it challenging to resolve the topological nodal lines experimentally" and reports "signatures": bands approaching nodal points along Gamma-M and Z-R (Fig. 2e arrows). No crossing, momentum-distribution analysis or loop mapping is shown, and the DFT panels need a rescaling by about three.

**Literature.** No outside source needed.

**Alternatives.** Two bands that approach each other may be gapped, or be unrelated to the calculated pair.

**Standard practice.** Show the crossing and its persistence along the loop (P-9).

**Strongest reading.** Some measured dispersions resemble bands that form nodal lines in DFT.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.9; Fig. 2e
- **Would settle it:** High-resolution cuts across the loop showing gapless crossings.
- **Summary:** Only signatures are seen, as the body itself says.

### B-03: ARPES resolves Weyl crossings

**Claim (verbatim).** "resolving the nodal lines and Weyl crossings" (Abstract)

**Internal evidence.** No ARPES figure or sentence in the results shows a Weyl crossing. The Weyl nodes appear only in the calculation (Supp. H, Fig. S10). One family lies at +51 meV, above EF, where 20 K photoemission has essentially no occupied states. ARPES was not taken at the nodes' stated kz values in any cut shown (W1, W2 at kz = 0.058, 0.094 1/Å).

**Literature.** No outside source needed.

**Alternatives.** None applies: there is no measurement to explain.

**Standard practice.** A dispersion through each node along kx, ky and kz (P-9).

**Strongest reading.** The calculation predicts Weyl nodes; none is observed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; p.9; Supp. Note H
- **Would settle it:** ARPES cuts through the predicted node positions, or removal of the words "and Weyl crossings".
- **Summary:** No data show any Weyl crossing. Headline in the abstract with no narrower experimental form.

### B-04: Drumhead states in the calculation

**Check.** Fig. 2c shows the calculated (001) surface spectrum with drumhead-like branches; this is a calculation, which the sentence states it as. It does not model the measured terminations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Shown as a calculated result.

### B-05: Renormalization factor of three

**Claim (verbatim).** "A striking observation is the band renormalization by a factor of three for bands close to the Fermi level" (p.9)

**Internal evidence.** Fig. 2d,e compare DFT and data visually. No fitted dispersions, velocities or uncertainty are given, and the factor of 1 below 0.3 eV is likewise by eye.

**Literature.** None needed.

**Alternatives.** A rigid shift, a different moment (A-05) or kz broadening could change the apparent ratio.

**Standard practice.** Fit band positions and state a range (P-3).

**Strongest reading.** Near-EF bands are narrower than in LSDA, roughly by a few times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e
- **Would settle it:** Extracted dispersions with fitted velocity ratios.
- **Summary:** The factor is an unfitted visual estimate.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
