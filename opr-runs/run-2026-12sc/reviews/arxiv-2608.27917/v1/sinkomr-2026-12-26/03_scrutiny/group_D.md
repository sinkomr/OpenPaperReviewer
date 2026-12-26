# Group D: Below TA

### D-01: the O(1) line disappears

**Check.** From the vector data of Fig. 3(a), the O(1) peak excess is 15.7 (120 K), 8.7 (115 K), 4.1 (110 K) and 0.5 (100 K, arbitrary units). The loss is progressive, under way at 115 K and complete by 100 K, at an unchanged position. Pulse conditions for this series are not stated, but the O(2) line stays.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The line is seen to fade between 120 and 100 K.

### D-02: in-plane order unchanged across TA

**Check.** The O(2) half width is 24, 26 and 22 kHz at 115, 110 and 100 K, and ref. 16 shows smooth La(2) 1/T1T down to about 80 K [C-002]. So no in-plane anomaly is seen at TA. The O(2) line does double in width by 20 K (49 kHz), which the paper does not mention; it lies far below TA.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No change at TA is visible in the O(2) line or the cited La(2) data.

### D-03: antiparallel stacking not stable below TA

**Claim (verbatim).** "implying that the antiparallel spin configuration through the Ni–O(1)–Ni bond is not particularly stable below TA" (Abstract)

**Internal evidence.** Only the loss of a line is observed. Sec. D says the reduction is "most likely caused by" broadening; Sec. 4 upgrades this to "the observation of a finite Hint(1) demonstrates the collapse". No field at O(1) is measured, no broadened O(1) component is isolated, and no integrated intensity or T2 is given.

**Literature.** No cited work reports an O(1) measurement. The single-crystal La(1) data of ref. 19 show no anomaly near 115 K [C-003].

**Alternatives.** (i) T2 wipe-out from slow charge or spin fluctuations; (ii) growing static disorder near apical vacancies; (iii) a charge instability near 110–140 K, which the paper itself raises; (iv) a change of stacking. The unchanged La(1) line across 115 K (D-04) gives no independent support for (iv).

**Standard practice.** Show where the lost weight went, or measure T2 and wipe-out fraction (P-14).

**Strongest reading.** The local environment or relaxation at O(1) changes between 120 and 100 K. A stacking change is one possible cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. D, Sec. 4, Fig. 3(a); C-003
- **Would settle it:** integrated intensity and T2 at O(1) from 130 to 90 K, or single-crystal spectra resolving the broadened line.
- **Summary:** A line is lost; a static field from a new stacking is inferred, not measured.

### D-04: La(1) field at most about 10 mT

**Check.** From the vector data of Fig. 4, the La(1) central width is 230, 240 and 257 kHz at 120, 100 and 20 K, and the 30 mT simulation is clearly broader than the data. The bound holds. Note that the width changes by only about 10 kHz between 120 and 100 K (reading error about 10 kHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured La(1) width excludes fields as large as 30 mT.

### D-05: slipped stacking excluded

**Check.** The point-dipole sum gives 27 mT at every La(1), in line with the paper's "approximately 30 mT", above the D-04 bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated field exceeds the observed bound.

### D-06: ferromagnetic stacking excluded

**Check.** The point-dipole sum gives 54 mT on half the La(1) sites (paper: at least 55 mT), and 98 mT on half the O(1) sites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated field far exceeds the observed La(1) broadening.

### D-07: canted AFM explains O(1) and La(1)

**Claim (verbatim).** "Consequently, we remark that the 17O(1)-NMR and 139La(1)-NMR results are simultaneously explained by the canted AFM stacking illustrated in Ia or IIa of Fig. 3(b)." (Sec. D)

**Internal evidence.** The scenario puts about ±11 mT on half the La(1) sites only below TA, with collinear antiparallel stacking (no La(1) field) above. The paper's own Fig. 4 shows the La(1) line nearly unchanged from 120 to 100 K (D-04), though an 11 mT field on half the sites need not broaden it much. No simulation of the canted case at La or O is shown.

**Literature.** The ±11 mT is taken from ref. 19. There the La(1) magnetic splitting sets in at about 150 K as a second-order transition and is already large at 137 K and 110 K (Fig. 2b, d), with no step near 115 K [C-003]. That is the temperature range where this paper requires zero La(1) field. Ref. 19 ascribes it to a double stripe with c-axis moments, in an oxygen-inhomogeneous crystal.

**Alternatives.** The La(1) field may come from the SDW itself (other moment directions, vacancies, or a different structure), not from canting below TA.

**Standard practice.** Simulate the proposed structure at all probed sites and temperatures (P-13).

**Strongest reading.** A canting of about 10° of the assumed moments would give about 11 mT at half the La(1) sites; nothing observed ties its onset to TA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. 4
- **Would settle it:** single-crystal La(1) spectra across 115 K on a sample that also shows the O(1) loss.
- **Summary:** The cited La(1) field already exists well above TA.

### D-08: canting gives a field at all O(1) sites

**Claim (verbatim).** "the canting of the AFM spins induces an appropriate Hint not only at all O(1) sites but also at half of the La(1) sites" (Sec. D)

**Internal evidence.** In the spin-spinless stripe (Ia), half the O(1) sites sit between two spinless Ni, at an inversion point of the stripe. A point-dipole sum of the canted components (05_methods.md) gives zero there and about 145 mT × sin θ on the other half; with θ ≈ 9.8° (the value giving 11 mT at La(1)) that is 25 mT on half the sites. The zero also holds if the canting sign alternates with the octahedral tilt. Half the O(1) line should then stay narrow, but at 100 K at most a few per cent of it remains (D-01).

**Literature.** Not needed.

**Alternatives.** Model IIa gives the other half a field in proportion to the tiny moment; whether that suffices depends on a moment the paper assumes small enough to leave O(2) field-free. A canting of the same sense on both magnetic stripes would reach every O(1), but it would also put a field at every La(1), against the paper's half-and-half pattern.

**Standard practice.** Calculate the field at each site (P-13).

**Strongest reading.** In Ia canting broadens half the O(1) sites.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b) model Ia, Fig. 3(a)
- **Would settle it:** a site-by-site field simulation of Ia and IIa compared with the O(1) intensity below 100 K.
- **Summary:** By symmetry, half the O(1) sites in Ia get no field.

### D-09: moments deviate from the a axis

**Claim (verbatim).** "This indicates that the direction of the Ni spins deviates slightly from the a-axis, thereby allowing the DMI to be active." (Sec. D)

**Internal evidence.** θ is the angle between Hint at La(2) and the EFG axis, not a moment direction. With D along a and collinear spins along a, the DM torque vanishes, as the paper notes.

**Literature.** Ref. 16 reports θ ≈ 88.3° and calls the a axis "the most possible direction" of the moments, excluding the c axis and in-plane directions not parallel to a [C-002]. It reads the near-90° angle as evidence for a, and reports no uncertainty that would make 1.7° significant.

**Alternatives.** θ differing from 90° can reflect the Hint direction of a tensor hyperfine field, or fit uncertainty, which ref. 16 does not quantify.

**Standard practice.** Quote the source's conclusion and justify departing from it (P-10).

**Strongest reading.** A small deviation is not excluded by ref. 16's fit, but is not shown. The paper's statement that θ is close to, but not exactly, 90° (Sec. D) leaves room for one, so the claim is unsupported rather than contradicted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Sec. D
- **Would settle it:** single-crystal determination of the moment direction.
- **Summary:** An angle of 88.3° without uncertainty shows no tilt, and its source read it as a-axis moments.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
