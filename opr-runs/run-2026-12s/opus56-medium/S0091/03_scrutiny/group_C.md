# Group C: Biased scanning of the ferroelectric sample

### C-01: weak bias dependence

**Check.** Fig. 3H runs from 1.24 to 3.6 Å over 14 scans to ±10 V, which is ångström-scale throughout. The text's '~1.8 Å' start is not what is plotted. Most of the rise comes at the last +10 V scan (2.1 to 3.6 Å), so the trend is accelerating when the series stops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3H stays below 4 Å through ±10 V, although it rises fastest at the last scan.

### C-02: leaky against ferroelectric

**Claim (verbatim).** "In contrast, the ferroelectric region shows only a modest increase in roughness, remaining confined to the ångström scale even with similar scanning protocol." (p. 6, Results; Fig. 3I)

**Internal evidence.** At scan 9 the leaky region is at 22.5 Å and the ferroelectric one below 2 Å. The protocols differ: at scan 6 the leaky region sees +9 V and the ferroelectric one +7 V (Fig. 3A). This does not undo the contrast, because after six scans at ±10 V the ferroelectric region is still at 3.6 Å (Fig. 3H). One point needs explaining. In Fig. 3I the ferroelectric curve peaks at scan 8 and falls at scan 9, but in Fig. 3H scans 8 and 9 rise from 1.52 to 1.58 Å. The nine points of Fig. 3I (1.26, 1.37, 1.36, 1.42, 1.50, 1.53, 1.60, 1.87, 1.69 Å) match scans 1, 2 and 5–11 of Fig. 3H. Two early low-bias scans seem to have been left out and the rest renumbered, which the paper does not say.

**Literature.** None cited.

**Alternatives.** Region-to-region variation, with one region per class.

**Standard practice.** Replicate regions and matched bias sequences would be usual (P-1, P-5).

**Strongest reading.** In the two regions shown, roughening differs by about a factor of ten at comparable maximum bias.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Results; Fig. 3I
- **Summary:** The tenfold contrast survives voltage matching; Fig. 3I appears to renumber the scans of Fig. 3H, and one region per class is shown.

### C-03: height step in the scanned area

**Claim (verbatim).** "a clear height contrast between the biased, scanned and cycled region and the area surrounding it (Figure 4A), with the scanned area appearing elevated by ~2 nm relative to the pristine surface." (p. 7, Results; Fig. 4A, 4B)

**Internal evidence.** Fig. 4A shows a square step with sharp edges. Fig. 4B gives 2.05 nm after four scans and 2.8 ± 0.3 nm after ten. Independently, the STEM thickness in Fig. S6 rises from 33.65 to 36.45 nm, or 2.8 nm. I recover 33.5 and 36.1 nm from the image and its scale bar.

**Literature.** Bias-written topography is well known on oxides [C-006].

**Alternatives.** Electrostatic force or tip-deposited material could fake an AFM step. The cross-section rules both out as the main cause.

**Standard practice.** Two techniques that fail differently agree, which is strong practice.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Results; Fig. 4A, 4B
- **Summary:** AFM (2–2.9 nm) and STEM thickness (+2.8 nm) agree on the size of the step.

### C-04: uniform rise in devices with wake-up

**Claim (verbatim).** "Devices exhibiting wake-up show a spatially uniform increase in surface height" (p. 1, Abstract; Fig. 4A)

**Internal evidence.** The measurement is on bare film next to a ferroelectric electrode, scanned with a biased Pt-coated tip (p. 6). No capacitor's height was measured. In Fig. 4A the raised square is saturated at the top of the colour scale, so its uniformity cannot be judged closely, though the low roughness (C-01) supports it.

**Literature.** Hafnia at a free surface can respond differently from a capped film, because the surface electrochemical state takes part [C-007].

**Alternatives.** Exchange with ambient oxygen and water under the tip, which a W-capped device does not have.

**Standard practice.** Topography over a biased capacitor, or cross-sections of a cycled one, would link the two (P-6).

**Strongest reading.** A tip-scanned area of bare film beside a ferroelectric electrode rises nearly uniformly by 2–3 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Results (region near an electrode); Fig. 4A, p. 8
- **Would settle it:** AFM height, or a cross-section, of a capacitor before and after electrical wake-up through its electrode.
- **Summary:** Shown for a tip-scanned area of bare film near an electrode, not for any device.

### C-05: height saturates

**Claim (verbatim).** "this height contrast develops progressively with successive scans (Figure 4B), with an initial sharp increase over the first four scans, followed by marginal increase over the subsequent scans" (p. 7, Results; Fig. 4B)

**Internal evidence.** Fig. 4B reads 0.27 (scan 0), 0.30, 0.47, 1.28, 2.05 nm at scan 4, then 2.24, 2.26, 2.44, 2.60, 2.92, 2.80 nm at scan 10 (± 0.05 nm). The later gain is 0.75 nm, 37 % on top of the scan-4 value and more than twice the error bar. Also, a 0.27 nm step exists at scan 0.

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** The bias at each scan is given only as 'similar' to 'Figure 4A', which shows no voltages (P-4); Fig. 3A is probably meant.

**Strongest reading.** Growth is fastest between scans 2 and 4, then slower but continuing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B, p. 8
- **Would settle it:** The bias sequence for Fig. 4B, and scans continued until the height stops changing.
- **Summary:** Growth slows after scan 4 but continues by a further 37 %, so no plateau is shown.

### C-06: pristine area does not switch

**Claim (verbatim).** "A characteristic butterfly loop and the phase signal showing no discernible switching." (p. 8, Results; Fig. 4C)

**Internal evidence.** In Fig. 4C the phase moves from about +49° to −16°, a change of 65°, with an offset between branches. It is not the 180° of full switching. The figure caption says the opposite of the text: 'PFM hysteresis loops indicating local polarization switching in the pristine region'.

**Literature.** C-006 reviews how electrostatic and ionic signals add to the piezoresponse in such loops.

**Alternatives.** Partial switching or a changing electrostatic background.

**Standard practice.** The loop sweeps to ±14 V, beyond the ±10 V used to wake the film, so the probe itself could alter the pristine state.

**Strongest reading.** The pristine spot shows no complete 180° reversal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4C and its caption, p. 8
- **Would settle it:** Loops from several pristine spots, with cycle-by-cycle data and a corrected caption.
- **Summary:** No 180° reversal, but the phase shifts by 65° and the caption says switching is seen.

### C-07: PFM confirms switching after cycling

**Claim (verbatim).** "a phase hysteresis exhibiting a phase contrast close to ~180°, confirming the presence of switchable polarization." (p. 8, Results; Fig. 4D)

**Internal evidence.** Fig. 4D shows phase plateaus at 29° and 208°, a 179° contrast, with a butterfly amplitude five times larger than in Fig. 4C. Capacitor PUND data (Fig. S3) show switching charge separately.

**Literature.** PFM loops with ferroelectric form also occur in non-ferroelectric oxides through ion motion and charge injection [C-006].

**Alternatives.** Electrochemical dipoles. They matter here because the scanned area is, on the paper's own account, one where oxygen has just moved.

**Standard practice.** Tests that separate the two, such as varying the a.c. amplitude or the read voltage, are recommended in C-006 and not reported (P-8).

**Strongest reading.** The cycled area gives a full 180° bias-reversible response, consistent with ferroelectric switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D, p. 8; C-006
- **Would settle it:** Contact-Kelvin or a.c.-amplitude-dependent PFM on the cycled area.
- **Summary:** A 180° loop is consistent with switching, but ion motion can produce the same loop and was not tested for.

### C-08: height change is wake-up

**Claim (verbatim).** "These results suggest that the increase in the height profile during the first few scans describe the topography changes associated with the wake-up effect." (p. 8, Results; Fig. 4)

**Internal evidence.** PFM was taken on an unscanned region and on the region that had been through the scan series, not after each scan. The change in switching therefore cannot be placed at scans 2–4. The capacitors wake up after 'a higher electric field' (Fig. S5), with loops to 13 MV/cm. Height grows between scans 2 and 4, when the bias, if it followed Fig. 3A, was only 2–4 V.

**Literature.** Refs. 10 and 11 describe such films as free of wake-up [C-004, C-005]; the paper acknowledges this.

**Alternatives.** An electrochemical change that accompanies biasing but is not what enables switching.

**Standard practice.** PFM or switching charge against scan number, with height on the same axis (P-6).

**Strongest reading.** After a series of biased scans the scanned area is taller and shows a 180° loop, unlike the unscanned area.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B–D, p. 8; Fig. S5, p. 21
- **Would settle it:** PFM loops after every scan alongside the height, to see whether both change at the same step.
- **Summary:** Height and switching both differ after the scan series, but switching was not tested during it.

### C-09: no current in the ferroelectric region

**Check.** Fig. S4 shows a uniform map below 10 pA, more than a thousand times less than the ~50 nA on the leaky sample. The bias at which it was taken is not given; the caption refers to the Methods, which do not state it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The map stays under 10 pA against ~50 nA in the leaky case, at an unstated bias.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
