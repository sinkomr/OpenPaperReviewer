# Group B: Interface resonance and band edges

### B-01: state on clean Pt at −1.1 V

**Check.** Fig. 3a (black) has a maximum near −1.1 V. The caption gives one set point (−3800 mV, 700 pA) "for all spectra", but the clean-Pt trace covers only about −2.0 to +2.2 V, so its conditions are unclear; this does not remove the maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The maximum is visible in Fig. 3a.

### B-02: quasi-1D surface resonance

**Claim (verbatim).** "We thus assign the (dI/dV )/(I/V ) feature on clean Pt(110) to a quasi-one-dimensional surface resonance." (§2.2, p. 3)

**Internal evidence.** The key observation, a 0.78 nm modulation across rows and none along them, is in Fig. S3, which was not available. The rest of the argument is literature (ARPES quenching with Br; DFT on unreconstructed Pt(110)), none of it opened.

**Literature.** Refs. 59, 60 not opened.

**Alternatives.** A topography-induced modulation of the tunneling conductance over missing rows at constant set point would give the same periodicity; whether S3 excludes it cannot be seen.

**Standard practice.** Dispersion (quasiparticle interference) or maps at the resonance energy (P-5).

**Strongest reading.** A state exists on clean Pt near −1.1 V.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, Fig. S3 not supplied
- **Would settle it:** Fig. S3, with conductance maps at −1.1 V.
- **Summary:** The deciding evidence is in unsupplied Fig. S3.

### B-03: modulation of Pt states across the moiré

**Claim (verbatim).** "causing a modulation of the Pt electronic states across the moiré" (Abstract)

**Internal evidence.** Fig. 3b shows conductance varying with the moiré period, including a weak modulation between about −1.5 and −0.5 V shown with enhanced contrast. That the modulated states are Pt-derived rests on continuity with the clean-Pt feature of Fig. 3a.

**Literature.** No source opened addresses h-BN/Pt(110) states.

**Alternatives.** Over an insulating layer whose height varies by 0.1 nm, a spectrum stabilized at one current and bias changes with tip height and barrier; normalization by I/V reduces this but does not remove it. h-BN-derived or hybrid states could also contribute in this window. Neither is tested (P-5). Missing-row spectra are not shown.

**Standard practice.** Reference spectra on clean Pt with the same tip and stabilization, and maps at the resonance energy (P-4, P-14).

**Authors' best reply.** h-BN has a wide gap (§1), so in-gap current must end in substrate states. This favours a substrate contribution, but the paper itself places N–Pt hybrid states in the gap (§2.3), and the continuity with the clean-Pt resonance is what is untested.

**Strongest reading.** Spectral weight between −1.5 and −0.5 V varies across the moiré; an origin in Pt surface states is plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Conductance maps at the resonance energies and clean-Pt, missing-row, hill and valley spectra taken with one tip and matched stabilization.
- **Summary:** A moiré modulation is shown; its Pt origin is inferred, not tested.

### B-04: resonance at −650 mV (valley) and −1500 mV (hill)

**Claim (verbatim).** "Its energy is shifted upwards to V ≈ −650 mV on the valleys (orange spectrum) and down to V ≈ −1500 mV on the hills (red spectrum), with significantly lower intensity on the hills." (§2.2, p. 3)

**Internal evidence.** In Fig. 3a the valley spectrum has a clear bump near −0.7 V. The hill feature near −1.45 V is a very slight shoulder, similar in size to other undulations of the same curves (near −2.3 and −3.3 V). No fit, background model or uncertainty is given; the methods say the peaks are broad and give no error bars.

**Literature.** None applicable.

**Alternatives.** The two bumps may be different states (for example one present only on valleys), not one state moved in opposite directions. Nothing tracks the feature continuously from valley to hill: the contrast-enhanced panel of Fig. 3b does not show a clearly dispersing branch at this display resolution.

**Standard practice.** Peak fits along the line cut showing the energy against position (P-6).

**Strongest reading.** A valley feature near −0.65 V and possibly a weak hill feature near −1.5 V; their identification with the clean-Pt resonance, shifted, is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Fitted peak energy against position along the line, or energy-resolved maps showing one state moving.
- **Summary:** The hill feature is marginal and the identity of both with the Pt resonance is not shown.

### B-05: barrier model agreement

**Claim (verbatim).** "The model predicts an upshift for small adsorbate-metal distances (here: valley), and a downshift for larger separations (hill), in agreement with our STS spectra in Figure 3." (§2.2, p. 4)

**Internal evidence.** No calculation for h-BN/Pt(110) is made and no distance is put into the model. The paper's distances are 0.33 nm (hill) and 0.224 nm (valley, 0.33 − 0.106). Its shifts from −1.1 V are about +0.45 V (valley) and −0.4 V (hill).

**Literature.** Ref. 61 [C-001] is a 1D model for graphene on Ag(111). Its Fig. 3 gives a shift near zero at 3.3 Å, a largest downshift of about 0.27 eV near 4.4 Å, and an upshift of more than 1 eV at 2.25 Å (read from the figure). Its authors write that they "can not confirm the predicted downshift of the interface state at large dC because this regime is not covered by real systems." It also starts from a Shockley surface state in a band gap, unlike the Pt resonance.

**Alternatives.** The hill and valley features may have other origins (B-04).

**Standard practice.** Evaluate the model, or the DFT already in hand, at the system's own distances (P-5).

**Strongest reading.** The direction of the trend with distance (higher energy where h-BN is closer) matches the model. The model curve does not give a 0.4 eV downshift at the hill distance, and gives no quantitative support for either value. The paper says quantitative agreement is not expected (§2.2), but §3 states the two-way shift without that caveat. The model crosses zero near 3.3 Å, so the sign at the hill is also marginal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001 (Fig. 3); paper: §2.2, §2.3
- **Would settle it:** A barrier-model or DFT calculation for h-BN/Pt(110) at 0.22 and 0.33 nm.
- **Summary:** At the paper's hill distance the cited model predicts almost no shift, not the reported downshift.

### B-06: rearrangement makes the resonance 2D

**Claim (verbatim).** "This rearrangement likely enhances orbital overlap along [001] (see Figure 1), weakening the confinement of the interface resonance perpendicular to the Pt rows and yielding a more two-dimensional, laterally delocalized interface resonance." (§2.2, p. 4)

**Internal evidence.** Asserted. The (1×5–6) missing-row structure still has missing rows; no calculation or measurement of anisotropy or dispersion under h-BN is shown. The claim is used to justify applying a 1D-potential model.

**Literature.** None cited.

**Alternatives.** The resonance stays quasi-1D within each terrace of 5–6 rows.

**Standard practice.** Dispersion or maps (P-5).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2
- **Would settle it:** DFT charge density of the resonance, or quasiparticle-interference maps under h-BN.
- **Summary:** No evidence is offered for the dimensional change.

### B-07: conduction-band onset 300 mV lower on valleys

**Check.** Fig. 3b shows the high-bias intensity setting in at lower bias on valleys in all three periods, and Fig. 3a marks about 1.9 and 2.2 V. No onset criterion is given, so the 300 mV is approximate (the paper says so in §4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The lower valley onset is visible in Fig. 3b.

### B-08: onsets differ because of B and N character

**Claim (verbatim).** "The distinctly different behaviors of the conduction band onset and valence band onset can be attributed to their differing elemental contributions" (§2.2, p. 4)

**Internal evidence.** The valence onset is described as ill-defined. No h-BN projected DOS over this range is shown.

**Literature.** Refs. 63, 64 not opened. Schulz et al. [C-002] report for h-BN/Ir(111) that occupied states are dominated by N and unoccupied by B, and that both move together with registry.

**Alternatives.** Overlapping Pt states and tip-height changes distort the occupied side.

**Standard practice.** Projected DOS over the measured window (P-15).

**Strongest reading.** Elemental character is a plausible contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2; C-002
- **Would settle it:** Computed B and N projected DOS from −3.5 to 2.5 eV at both sites.
- **Summary:** Plausible from known band character, not shown for this system.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07
- Registry changes made in this phase: none
