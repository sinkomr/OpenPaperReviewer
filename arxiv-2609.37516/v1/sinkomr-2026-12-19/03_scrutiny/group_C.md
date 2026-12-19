# Group C: Biased AFM, height contrast and PFM on the ferroelectric film

### C-01: Roughness of the ferroelectric region stays small

**Claim (verbatim).** "the surface roughness in this area shows only a weak dependence on the applied sample bias, remaining on the scale of a few angstroms Å even at higher voltages." (p. 6)

**Internal evidence.** Fig. 3H, read at 300 dpi: 1.24 A (scan 1), 1.58 A (scan 9), 1.86, 1.69, 2.24, 2.07 A (scans 10-13) and 3.57 A at scan 14 (+10 V); reading uncertainty +-0.03 A. Fig. 3G shows granular roughening at scan 14. The roughness is therefore 2.9 times its starting value at the end and rising steeply on the last scan, but below 4 A throughout, against 15 A for the leaky film after six scans. The paper acknowledges the late rise ("Any subsequent increase in roughness at higher voltages and/or extended cycling can be attributed to the onset of leakage effects", p. 9). The bias protocol reaches +-10 V from scan 9 on and the final scan is the largest change.

**Strongest reading.** Up to 14 scans at up to +-10 V, the RMS roughness stays below 4 A, but it rises 2.9-fold and accelerates at the end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A, 3G, 3H; p. 9
- **Would settle it:** extend the series until roughening saturates and give the roughness against cumulative voltage dose for both films.
- **Summary:** Roughness stays below 4 A but rises 2.9-fold and accelerates on the last scan at +10 V.

### C-02: Leaky versus ferroelectric region under "similar scanning protocol"

**Claim (verbatim).** "In contrast, the ferroelectric region shows only a modest increase in roughness, remaining confined to the ångström scale even with similar scanning protocol." (p. 6)

**Internal evidence.** The two protocols differ (Fig. 2A: -2, 2, -5, 5, -9, 9, -9, -9, -9 V; Fig. 3A: -2, -4, 2, 4, -7, 7, -8, 8, -10, 10, ... V). Fig. 3I plots the ferroelectric region only for scans 1-9, so it leaves out scans 10-14, where its roughness rises. Its scan 8-9 values in Fig. 3I (about 1.85 and 1.7 A) differ by 0.2-0.3 A from Fig. 3H (1.52, 1.58 A). Still, the leaky region roughened on first exposure to 9 V (scan 5) while the ferroelectric region was at 1.58 A after its first exposure to -10 V (scan 9), so the contrast is real at comparable first-exposure amplitudes. Each case is one region on one film, tip identity and wear are not stated, and the number of repeats is one.

**Alternatives.** A fresh tip, humidity and contact force differ from session to session; no repeat on a second region or with another tip is shown (P-6, P-19, P-28).

**Strongest reading.** In one region each, the leaky film roughened at the first exposure to 9 V while the ferroelectric film stayed smooth through the first exposures to 8-10 V; the two protocols differ and the comparison is a single pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, 3A, 3H, 3I
- **Would settle it:** the same voltage sequence on several regions of each film with fresh tips.
- **Summary:** The contrast holds at first exposure to 8-10 V, but the protocols differ, Fig. 3I stops at scan 9 and each film has one region.

### C-03: The biased region is raised by about 2 nm

**Check.** Fig. 4A shows a raised square on a +-2.5 nm scale; Fig. 4B gives 2.05 nm at scan 4 and 2.79 nm at scan 10 (error bars +-0.2 to +-0.3 nm, which the caption says reflect roughness, not measurement uncertainty). The STEM comparison in Fig. S6 gives +2.80 nm (33.65 to 36.45 nm), in agreement. The value at scan 0 is 0.25 nm, an offset before any bias that the text does not explain. The paper does not say whether Figs. 3 and 4 are the same film or region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A-B, Fig. S6
- **Summary:** AFM (2.0-2.9 nm) and STEM (2.8 nm) agree on a raised biased region.

### C-04: Shape of the height growth

**Check.** Fig. 4B: 0.25 nm (scan 0), 2.05 nm (scan 4), 2.24 nm (scan 5), 2.79 nm (scan 10). The first four scans give +1.8 nm; scans 5-10 give +0.55 nm to +0.7 nm, about two error bars, so "marginal" describes a smaller but not negligible rise. The scan protocol is "similar" to Fig. 4A and not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4B rises 1.8 nm in four scans and 0.6-0.7 nm in the next six.

### C-05: PFM in the raised region confirms switchable polarization

**Claim (verbatim).** "measurements performed on the elevated region (bias-cycled region, Figure 4D) display well-defined ferroelectric switching, with clear butterfly-shaped amplitude loops and a phase hysteresis exhibiting a phase contrast close to ~180°, confirming the presence of switchable polarization." (p. 8)

**Internal evidence.** Fig. 4D (300 dpi): the phase steps from 28.6 to 208 deg with transitions near -3 V and +4 V, a clean 180 deg hysteresis. The amplitude is not a symmetric butterfly: it rises from about 130 pm to 580 pm with bias and returns by a different branch, with 250-270 pm near -8 V, a one-sided, step-like loop. With the stated 0.65 V a.c. drive, 580 pm is about 890 pm/V. The pristine region (Fig. 4C) also shows a hysteretic phase change of about 65 deg and an amplitude step of 200 to 75 pm. One loop is shown per region; no off-field loop, drive-amplitude dependence, domain writing, or non-ferroelectric reference is given.

**Literature.** Balke et al. (C-011, abstract) show that "mechanisms unrelated to ferroelectricity can induce ferroelectric-like characteristics through charge injection and electrostatic forces on the tip".

**Alternatives.** Charge injection and electrostatics at a bare surface that has just been biased to +-10 V; electrochemical changes of the surface layer (the same measurement shows the layer has changed by 2 nm). The paper excludes none of them by measurement.

**Standard practice.** On-field and off-field loops, a drive-amplitude series, a switching-spectroscopy map and a reference sample (P-23, P-24, C-011).

**Strongest reading.** The raised region gives a hysteretic 180 deg PFM phase loop that the pristine region does not (about 65 deg); that this is polarization switching, not charge injection or electrochemistry, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C-D, Methods p. 13; C-011
- **Would settle it:** off-field loops and drive-amplitude dependence on both regions, plus switching maps with written domains.
- **Summary:** A 180 deg phase hysteresis is shown, but the amplitude loop is one-sided and the loop is not separated from charge injection; "confirming" is too strong.

### C-06: The pristine region shows no discernible switching

**Check.** Fig. 4C: the phase drifts from 49 to -16 deg (65 deg) with a visible loop opening, and the amplitude falls from 200 pm to 75 pm with hysteresis between the sweeps. That is a weak, incomplete response, not none; against the biased region (180 deg, 130-580 pm) the contrast is real.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Summary:** The pristine loop is weaker (65 deg) than the biased one (180 deg), but it is not flat.

### C-07: The height rise is the topography change of wake-up

**Claim (verbatim).** "These results suggest that the increase in the height profile during the first few scans describe the topography changes associated with the wake-up effect." (p. 8)

**Internal evidence.** The wake-up here is defined by the tip-scanned region of a bare film (Fig. 4), not by a capacitor. The capacitor wake-up in Fig. S5 was reached "by a applying a higher electric field", and no height of any capacitor (or of a region under an electrode) before and after cycling is shown. The PFM contrast (C-05) is the only link, and that is not secure. The "first four scans" are scans of 0 to +-9 V amplitude with the tip as electrode; the paper does not relate the bias or field to a capacitor wake-up field (Ec about 3.5 MV/cm, Fig. S3).

**Alternatives.** The height rise is a response to the scanning bias on a bare surface (ambient adsorbates, tip-induced oxidation, charge injection) that would also appear on a film that does not wake up; no measurement excludes this.

**Standard practice.** A link between a local height change and wake-up needs the same measurement on a device before and after cycling (P-6, P-7, P-12).

**Strongest reading.** Tip-biased scanning of a ferroelectric-film region raises it by 2-3 nm and the raised region gives a larger PFM phase hysteresis; an association with capacitor wake-up is suggested, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S5, p. 8; C-011
- **Would settle it:** height of a W/YHO/LSMO capacitor (or the film beside its edge) before and after wake-up cycling, with a leaky and a non-woken film as controls.
- **Summary:** No measurement links the tip-induced height rise to capacitor wake-up; the PFM contrast is the only link and it is not secure.

### C-08: Samples are not wake-up free

**Claim (verbatim).** "although epitaxial hafnia-based capacitors on LSMO/STO platform are described as wake-up free8,10,11, in practice our samples still require a few cycles (weak wake up) or large initial voltage to trigger the ferroelectric behavior (Figure S5)." (p. 8)

**Internal evidence.** Fig. S5 shows one capacitor before and after wake-up "by a applying a higher electric field": both loops are rounded (P to 16-19 uC/cm2) with box-like current plateaus, and the "after" loop has only weak current peaks near +4 and +8 MV/cm. The change is modest and the loops look leakage-dominated (C-012). A few cycles of weak wake-up is not shown. The Introduction already says that epitaxial films "generally show minimal wake-up behavior" and that "a few initial switching cycles are sometimes necessary" (p. 2).

**Literature.** For ref. 8 only the arXiv preprint was read (C-006); it does not discuss wake-up. Refs. 10 and 11 could not be read beyond the metadata and an abstract (C-004, C-005). The "wake-up free" description is unverified.

**Strongest reading.** One capacitor changed its loop after a high-field treatment; the loops look leakage-affected, and the description of the literature is unverified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S5, p. 2, p. 8; C-006
- **Would settle it:** PUND before and after cycling on several capacitors, and the cited papers' own wake-up statements.
- **Summary:** One capacitor changes after high-field treatment; the loops look leaky and the "wake-up free" citation is unchecked.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07
- Registry changes made in this phase: none
