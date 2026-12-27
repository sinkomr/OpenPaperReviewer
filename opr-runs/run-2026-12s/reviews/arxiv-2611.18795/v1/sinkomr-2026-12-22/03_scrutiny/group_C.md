# Group C: Cleaning, polymers, substrate

### C-01: suppression from PMMA residue

**Claim (verbatim).** "The suppressed thermal conductivity observed in our BLG samples is likely ascribed to extrinsic phonon scattering induced by PMMA residues" (Results, p5)

**Internal evidence.** All measured ribbons carry residue or residue-derived carbon; none is shown clean (P-7). Cleaning did not restore κ.

**Literature.** Pettes et al. attribute similar BLG values to a polymer layer seen in TEM [C-001]; Mercado et al. find suspended single-layer κ depends on residue coverage and cluster spacing (905 to 3100 W/(m·K), Raman method) [C-014].

**Alternatives.** Edge disorder is unlikely at 4 µm width (B-03 estimate). Electron-beam carbon from SEM imaging, wet-transfer contamination or damage during RIE and transfer are not excluded.

**Standard practice.** A residue-free reference (dry transfer, or a clean control measured on the same platform) would be expected to assign the cause.

**Strongest reading.** Residue is a likely main contributor, consistent with prior work. The paper words it as 'likely'.

**Authors' reply considered.** The wording is hedged (p5), TEM shows residue (p7) and earlier work attributes similar values to residue [C-001, C-002]; no clean control isolates PMMA. Where later conclusions treat the attribution as settled, this is judged under E-01 and E-02, so the finding here calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S3; C-001; C-014
- **Would settle it:** A κ length series on polymer-free BLG from the same crystal and platform.
- **Summary:** No residue-free control isolates PMMA from other causes.

### C-02: vacuum laser cleans best

**Check.** Figs. 3a,b show a visual change and Fig. 3h a partial removal. SEM images after the other treatments are not shown, so 'most pronounced' cannot be compared.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a,b; p5
- **Would settle it:** SEM or TEM after each of the four treatments.
- **Summary:** No images of the other treatments support the ranking.

### C-03: no change after laser cleaning

**Check.** Fig. 3c: S3 (vacuum laser) 0.66→0.66 ×10^-7 W/K, S4 (air laser) within about 4% at 303 K. The sentence follows the laser description; annealing is judged under C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Laser-treated samples overlap before and after.

### C-04: robust to rigorous cleaning

**Claim (verbatim).** "robust to rigorous surface cleaning" (Abstract)

**Internal evidence.** Fig. 3c, one sample per treatment, lengths not given. Laser: no change. CO2: S2 falls from 1.66 to 1.53 ×10^-7 W/K at 303 K (8±3%), outside its error bars at most temperatures above 200 K. If S2 has the series R_c = 2.05×10^6 K/W (assumption), sample resistance rises from 3.97 to 4.49 ×10^6 K/W, so κ falls about 11%. H2/Ar: S1 is lower by about 26% at 122 K and 5–11% at 150–270 K; at 303 K the 'before' point cannot be separated in the plot. Treatments leave residue as carbon (TEM, EELS).

**Literature.** Jo et al. report a higher κ (880±60) for a different BLG sample annealed in air [C-002]; it is not a before-and-after comparison, so it only suggests that preparation can matter.

**Alternatives.** The CO2 drop may be further carbonisation or damage to graphene (Fig. S3: broad D band, weak 2D).

**Standard practice.** Replicates per treatment, and surface characterisation on the measured devices, are absent (P-17).

**Authors' reply considered.** 'No significant changes' (p6) holds for both laser routes; the annealing changes are modest and SI 1.3 reads the new Raman band as carbonised residue. No treatment raised κ. The abstract's 'rigorous surface cleaning' still has to be narrowed to what left G unchanged.

**Strongest reading.** Laser cleaning left G unchanged; annealing changed it by a few to 25% depending on treatment and temperature. No treatment raised κ, and none removed the residue.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, S3
- **Would settle it:** Replicate devices per treatment with κ extracted before and after and residue coverage measured.
- **Summary:** Annealed samples drop beyond error bars, and cleaning did not yield clean surfaces.

### C-05: values within 600±50

**Check.** Fig. 3f: 573 to 635 W/(m·K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All bars lie in the band.

### C-06: no distinction among samples

**Claim (verbatim).** "no obvious distinction in thermal conductivity was found among the samples" (Results, p7)

**Internal evidence.** Fig. 3f: PMMA 950K 577±16, 50K 597±25, laser 573±4, PPC 635±15, substrate 630±25. PPC and substrate are about 10% above PMMA 950K and laser, a difference of about 2.6σ and 4σ for PPC using the plotted bars. Bars are repeat-measurement SD of, apparently, single devices; device-to-device spread (about ±7% in Fig. 2d) is the relevant error.

**Literature.** No external source needed.

**Alternatives.** Single-device variation could explain the offsets.

**Standard practice.** Sample number per bar and the unit of replication are not stated (P-17).

**Strongest reading.** All five are within about 10%; neither equality nor a small difference is resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Several devices per category with device-to-device spread.
- **Summary:** Bars cannot test equality at the 10% level.

### C-07: contamination scattering saturated

**Claim (verbatim).** "the scattering of acoustic phonons by surface contamination in our samples has already reached a saturation" (Results, p7)

**Internal evidence.** Residue amount is never quantified or varied; saturation is inferred from similar κ for different polymers and support.

**Literature.** Mercado et al. find κ in suspended single-layer graphene varies with residue coverage and cluster separation [C-014], a different layer number and method.

**Alternatives.** Similar κ could follow from similar coverage in every device, with no saturation.

**Standard practice.** A saturation claim needs a dose series with measured coverage (P-9).

**Authors' reply considered.** The simulation levels off from about 0.01 ML (Figs. 4b, S5). That shows a plateau in the model; coverage on the measured devices is unknown and the model is not tied to them.

**Strongest reading.** κ is similar across the polymers tried.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-014
- **Would settle it:** κ against measured residue coverage, including values well below the present level.
- **Summary:** No coverage series exists, so saturation is inferred, not measured.

### C-08: robust to SiNx substrate

**Claim (verbatim).** "robust to … amorphous silicon nitride substrates" (Abstract)

**Internal evidence.** One supported device (Fig. S4). SiNx is removed by subtraction: R_total = R_c + (1/R_SiNx + 1/R_BLG)^-1 and R_bare = R_c + R_SiNx. The SiNx bridge is monolithic with the islands, so the part of R_c that is the graphene interface should not be in series with the SiNx branch (the device-internal part of the lumped R_c, p5, legitimately is), and heat exchange between sheet and SiNx is distributed. R_total, R_bare, L and the R_c used are not reported, so κ = 630 cannot be recomputed. No length series of supported devices is shown.

**Literature.** Sadeghi et al. supported BLG on SiO2 [C-013] reads about 640 W/(m·K) at 300 K in Jo et al.'s Fig. 4 [C-002], consistent with the paper's value. Single-layer supported values are about 600 [C-009].

**Alternatives.** Poor conformal contact (residue between sheet and SiNx) could make the support nearly irrelevant; RIE removal of the sheet may also alter SiNx.

**Standard practice.** Report the raw resistances and test the circuit (P-11, P-22).

**Strongest reading.** One supported device gave κ comparable to suspended ones, consistent with literature; the subtraction is not verifiable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 1.4; C-013; C-002
- **Would settle it:** Report R_total, R_bare, geometry and a supported length series; verify contact by AFM.
- **Summary:** One device, unreported raw data and a questionable series R_c.

### C-09: partial removal by laser

**Check.** Fig. 3h shows patches of clean BLG and amorphous carbon; Fig. 3g a continuous coating. TEM specimens are separate from measured devices. p7 calls pre-cleaning residue 'discretely distributed' although the image is labelled 'PMMA coating'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Images show partial removal.

### C-10: oxygen signal removed

**Check.** Fig. 3i: the O K-edge near 540 eV is strongly reduced after cleaning, with a small residual, on the TEM specimen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Spectrum shows near removal of oxygen.

### C-11: laser carbonises PMMA

**Check.** Loss of oxygen with remaining amorphous material supports the hedged 'suggests'. Hydrogen is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** EELS and TEM are consistent with carbonisation.

### C-12: carbon layer explains unchanged κ

**Check.** Persisting carbon is shown on TEM specimens; its density and coverage on the measured devices are not quantified, and the annealed samples did change (C-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3h, 3c
- **Would settle it:** Coverage and κ measured on the same devices.
- **Summary:** Plausible for laser cleaning; coverage not measured.

### C-13: D band not oxidation

**Check.** The broad D band and reduced 2D band after annealing (Fig. S3) are attributed to carbon from residue on the basis of cited mechanisms (not opened). Damage or etching of graphene by CO2 at 500 °C is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, SI 1.3
- **Would settle it:** Annealing a residue-free BLG control and re-taking Raman and κ.
- **Summary:** Damage to graphene is not excluded by any measurement.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07, C-08
- Registry changes made in this phase: none
