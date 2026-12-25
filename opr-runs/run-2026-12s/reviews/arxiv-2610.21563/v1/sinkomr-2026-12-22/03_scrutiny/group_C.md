# Group C: Optics and Raman

### C-01: p-type doping

**Claim (verbatim).** "deposition of the PEDOT:PSS overlayer induces a pronounced blue shift (~10 cm⁻¹) of the graphene 2D peak, indicating a moderate p-type doping of the graphene layer" (Sec. 3, p.8; Abstract)

**Internal evidence.** The inset gives 2682 and 2692 cm-1. The black reference trace is labelled Gr/n-Si and the red trace PP/Gr/SiO2/n-Si. The text says "on the same sample", but these are bare-Si and oxide regions, so substrate differs as well as coating. The 2D peak of the doped sample is weak on a large PEDOT:PSS background. No G-peak position (PEDOT:PSS bands cover it, Fig. 1f), sheet resistance or carrier measurement is given.

**Literature.** Both strain and doping move the 2D and G peaks, and separating them needs both [C-005]. Annealing of graphene with residue also blue-shifts 2D [C-006]. Ref [39] abstract concerns residue removal and does not settle the point [C-009].

**Alternatives.** Strain from the spin-coated, baked polymer film (150 C); substrate difference; an extra bake. None is excluded.

**Standard practice.** Same-spot before and after, G and 2D correlation, spread over a map (P-5, P-14).

**Strongest reading.** The 2D peak differs by about 10 cm-1 between the two samples, which is consistent with, but does not show, hole doping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-005; C-006
- **Would settle it:** G and 2D mapping of the same graphene before and after coating, or Hall measurement.
- **Summary:** A 2D shift alone, possibly across substrates, is consistent with p-doping but does not demonstrate it.

### C-02: antireflection

**Claim (verbatim).** "This substantial reduction confirms that PEDOT:PSS functions as a highly effective antireflection coating" (Sec. 3, p.13; Abstract; Conclusions)

**Internal evidence.** Fig. 4b: the two coated cells reflect far less than Gr/n-Si between about 500 and 1000 nm, with a minimum near 650-700 nm, and EQE rises there (Fig. 4a).

**Literature.** A quarter-wave estimate, 4 x 1.45 x 100 nm = 580 nm (assumed index 1.45), is consistent with a minimum in this region. Ref [22] was not opened [C-014].

**Alternatives.** Texture or scatter differences are unlikely on the same substrates.

**Standard practice.** Adequate for this claim.

**Strongest reading.** PEDOT:PSS acts as an antireflection layer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Reflectance and EQE agree.

### C-03: 5 % reflectance

**Claim (verbatim).** "the reflectance of both PEDOT:PSS-based devices drops markedly, reaching as low as approximately 5% near 700 nm." (Sec. 3, p.13; Conclusions)

**Internal evidence.** The reflectance y axis in Fig. 4b has tick marks but no numbers, so no value can be read. If the ticks run 0-100 in steps of 20 as in Fig. 4a (assumption), the minimum is about 7 %.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** A labelled axis (P-8).

**Strongest reading.** The coated cells reach a low minimum near 700 nm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** A numbered axis or the data.
- **Summary:** The axis is unnumbered.

### C-04: EQE enhanced

**Check.** Fig. 4a: peaks of about 66 % (PP) and 69 % (trilayer) near 630-650 nm, against 61 % for Gr/n-Si.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p.13
- **Summary:** Read directly from the spectra.

### C-05: Jsc difference from recombination

**Claim (verbatim).** "This discrepancy is likely attributable to the higher recombination rate in the PP/n-Si device, as evidenced by the shorter τrec observed in the TPV measurements" (Sec. 3, p.13)

**Internal evidence.** The claim explains why PP/n-Si has lower Jsc than the trilayer. EQE, measured at short circuit, is nearly the same for the two (66 vs 68.5 % at the peak; integrals 20.7 vs 21.0 mA/cm2) [C-016], so it shows no matching collection loss. PP/n-Si also has the higher Voc.

**Literature.** TPV decay at open circuit can be capacitive rather than a recombination lifetime [C-007].

**Alternatives.** Illumination or area differences in J-V; scatter between cells.

**Standard practice.** Collection efficiency from IQE or intensity-dependent Jsc (P-11, P-15).

**Strongest reading.** The PP/n-Si cell has faster open-circuit voltage decay; no link to its Jsc is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4a; Fig. 2a; C-007; C-016
- **Would settle it:** Intensity-dependent J-V and masked EQE-consistent Jsc.
- **Summary:** The EQE does not reproduce the current difference being explained.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
