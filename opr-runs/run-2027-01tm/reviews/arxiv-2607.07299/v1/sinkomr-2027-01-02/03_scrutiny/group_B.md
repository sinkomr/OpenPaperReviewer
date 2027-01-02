# Group B: Theory of the interface Hall effect

### B-01: Interface symmetry allows h along c

**Claim (verbatim).** "The heterostructure reduces the magnetic space group to 156.51, lifting the {C6zT|00 1/2}-enforced cancellation of Berry curvature inherent to bulk CrSb and thereby yielding a finite Berry curvature, as illustrated in Fig. 1b" (p.4, Fig. 1b)

**Internal evidence.** A (0001) interface breaks the screw operation, so h ∥ z is allowed. The same symmetry also allows a net moment along z: as a magnetic point group the bilayer is ferrimagnetic, not altermagnetic, which matters for reading any AHE as a Néel-vector probe (see D-05).

**Literature.** General symmetry reasoning; no outside source needed.

**Alternatives.** Any interface or capping layer that breaks the operation would do the same.

**Standard practice.** Symmetry arguments give permission, not size. (P-6)

**Strongest reading.** A spontaneous AHE is symmetry-allowed in the bilayer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 1b
- **Summary:** An interface with PtTe2 removes the operation that cancels the Hall vector.

### B-02: Interfacial gaps enhance curvature

**Claim (verbatim).** "the strong interfacial interaction between Cr d orbitals and PtTe2 opens band gaps near the Fermi level and creates new hotspots in momentum space, further enhancing the Berry curvature (Fig. 1c)" (p.4)

**Internal evidence.** Fig. 1c is a map for the heterostructure only; no gapped bands or isolated-layer comparison appear in the main text.

**Literature.** None needed.

**Alternatives.** Hotspots can come from folding of the supercell.

**Standard practice.** Band structures with and without the interface, and the DFT parameters, would be shown. (P-6)

**Strongest reading.** DFT gives a finite curvature for the modelled interface.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1c
- **Would settle it:** Figs. S3–S8 and the DFT inputs.
- **Summary:** Fig. 1c shows curvature but no band comparison; the analysis is in unavailable supplement.

### B-03: Computed AHC is odd in L

**Claim (verbatim).** "the PtTe2/CrSb heterostructure exhibits a significantly larger anomalous Hall conductivity (AHC) than isolated altermagnets (Fig. 1d), with both the Berry curvature and AHC reversing sign upon Néel vector switching in CrSb (Fig. S4)" (p.4, Fig. 1d)

**Internal evidence.** Fig. 1d shows mirror-image σxy(E), of order 100 S/cm near E_F. "Larger than isolated" is trivially true for an isolated L ∥ c CrSb, which has zero by symmetry. Reversing the whole magnetic configuration must reverse σxy, so the oddness does not separate L from the interfacial moment.

**Literature.** None needed.

**Alternatives.** Not applicable to a computed result.

**Standard practice.** Convergence parameters are not given in the main text. (P-6)

**Strongest reading.** As written, within the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Fig. 1d shows opposite σxy for L+ and L−, and isolated CrSb has none by symmetry.

### B-04: Curvature attributed to Cr d states

**Check.** The main text shows nothing for this attribution; it cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.4
- **Would settle it:** Figs. S5–S8.
- **Summary:** Evidence is entirely in Figs. S5–S8, which were not available.

### B-05: Readout via altermagnetic proximity

**Claim (verbatim).** "This engineered interface enables anomalous Hall readout via altermagnetic proximity effect" (Abstract)

**Internal evidence.** A hysteretic AHE with near-full remanence is shown (Fig. 2f). The "altermagnetic proximity" mechanism imprints the momentum-space spin splitting of the altermagnet on the neighbour. No measurement here depends on that splitting. The text also says an interfacial moment is "important for the observation of AHE", and the AHE persists to a "Curie temperature" of 230 K, well below the quoted T_N of 350 K.

**Literature.** Chen et al. [34] (preprint, full text) is theory for a Dirac surface state on an altermagnet, probed by tuning an in-plane field; it is not this geometry or material [C-011]. [35] was not opened.

**Alternatives.** (i) Proximity-induced or intermixed ferromagnetism at the interface (Cr–Te or Cr–Pt–Te phases are a hypothesis) with its own perpendicular anisotropy: gives the same hysteresis, TC below T_N and AHE. The CrSb and PtTe2/Cr controls (Fig. S17, unseen) argue against PtTe2/Cr alloys but not against phases formed only where Sb, Te and Cr meet. (ii) Uncompensated CrSb surface moment coupled to L: gives an L-linked signal but not altermagnetic proximity.

**Standard practice.** A mechanism claim needs a comparison that changes only the altermagnetism, for example a non-altermagnetic antiferromagnet of similar interface chemistry, or an orientation dependence predicted by the g-wave form factor. PtTe2/Cr2O3 (Fig. S6) differs in many respects. (P-4, P-6, P-10)

**Strongest reading.** The PtTe2/CrSb bilayer has a perpendicular, hysteretic AHE that the single-layer controls are reported not to show.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, pp.5–6; C-011
- **Would settle it:** A direct probe of L (XMLD or XMCD-PEEM, or NV/MOKE imaging) correlated with the sign of R_xy.
- **Summary:** An AHE appears in the bilayer; that it arises by altermagnetic proximity and reads the Néel order is not isolated experimentally.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
