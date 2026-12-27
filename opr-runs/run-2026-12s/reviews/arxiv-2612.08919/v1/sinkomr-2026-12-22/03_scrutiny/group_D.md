# Phase 3: Group D, Neutron diffraction and magnetic structure

### D-01: No superlattice reflections

**Claim (verbatim).** "No extra superlattice reflections were detected." (Sec. III B, Fig. 6)

**Internal evidence.** Fig. 6 shows the same pattern at 1.7 and 15 K, in the (hk0) plane only.

**Literature.** Ref. [25] reports k = 0 from single-crystal diffraction [C-001].

**Alternatives.** Weak satellites below the colour scale.

**Standard practice.** Difference map would help.

**Strongest reading.** No strong satellites in (hk0).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The maps match above and below TN.

### D-02: SF intensities tied to TN

**Claim (verbatim).** "we consistently performed temperature scans up to 9 K, across the TN , where the magnetic intensities should disappear (Figs. 7a-b)" (Sec. III B)

**Internal evidence.** Fig. 7a: (43 to 18) cps, still about 32 at 6 K: (32-18)/(43-18) = 0.56 of the low-T signal. Fig. 7b: (140-127)/(151-127) = 0.54. NSF is flat, a good control.

**Literature.** Ref. [25] reports a neutron transition at about 7 K [C-001].

**Alternatives.** A thermometer offset on TAS-1, critical scattering collected by an elastic setting with finite energy resolution, or sample-dependent TN.

**Standard practice.** State and explain the onset temperature.

**Strongest reading.** A temperature-dependent spin-flip signal that vanishes by about 7.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a,b
- **Would settle it:** A temperature calibration on TAS-1 or Cp on the same crystal.
- **Summary:** Intensity survives to about 7.5 K, above the 6 K TN, without comment.

### D-03: (200) shows a b-axis component

**Claim (verbatim).** "it directly points to the presence of the magnetic moment component along the b-axis" (Sec. III B, Fig. 7b)

**Internal evidence.** Calculation: with 2(1) primed and the a glide unprimed, F(200) keeps only m_b for any set of general positions, and m_b is perpendicular to (200). So the Fig. 7b signal requires m_b. NSF leakage accounts for the flat background: 118/0.05/20 = 118 cps.

**Literature.** Ref. [25] assumed moments along a only [C-001].

**Alternatives.** Holds only if the symmetry is right (see D-07).

**Standard practice.** Adequate given the symmetry.

**Strongest reading.** The statement as written, within P2'1/a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** In P2'1/a the (200) magnetic structure factor contains only the b component.

### D-04: Flipping ratio about 20

**Claim (verbatim).** "The flipping ratio obtained, defined as the ratio between the intensities in the NSF and SF channels, was found to be around 20." (Sec. III B)

**Internal evidence.** 2360 cps NSF / 20 = 118 cps, close to the 127 cps SF background.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** The statement as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** The (200) background is consistent with it.

### D-05: Noncollinear ground state from polarized neutrons

**Claim (verbatim).** "Polarized neutron diffraction reveals a noncollinear magnetic ground state" (Abstract; Sec. III C)

**Internal evidence.** (200) gives m_b (D-03). Within P2'1/a, nonzero m_a and m_b make symmetry-related moments noncollinear. But the model is non-unique, assumes equal moments, shows no observed-versus-calculated intensities, and Fig. 7c has intensity the group forbids (D-07).

**Literature.** Ref. [25] reports forbidden reflections at 15 K and suggests P-1 [C-001]; Ref. [17] finds a collinear structure from its DFT couplings [C-003].

**Alternatives.** A different symmetry, twins or domains. The paper's P-1 model (collinear AFM chains with a free angle per chain, Sec. III C) includes tilted collinear structures and is reported as significantly worse, but without numbers.

**Standard practice.** Refinement statistics for all candidates and an extinction check (P-14).

**Strongest reading.** The ordered moment has a b component in addition to the a component found before, so the earlier a-only collinear model is incomplete.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b,c, Fig. 8, Sec. III C; C-001
- **Would settle it:** Table of observed and calculated intensities for all 23 reflections, with R factors for the Fig. 8 models and the collinear P-1 model.
- **Summary:** Both a and b components are plausible; the arrangement depends on a symmetry and fit that are not shown to hold.

### D-06: Moments confined to the ab plane

**Claim (verbatim).** "the Pz channel data (neutron spin perpendicular to Q and normal to the horizontal plane), as shown in the SM, do indeed show absence of the moment component along the c-direction" (Sec. III B; Abstract)

**Internal evidence.** Only the statement is in the paper. The bulk data (no H||c transition) are indirect.

**Literature.** Ref. [27] also infers ab-plane moments from magnetization [C-002].

**Alternatives.** A small c component below the sensitivity.

**Standard practice.** An upper limit on m_c.

**Strongest reading.** The authors report no c component in Pz data (supplement), and the absence of any transition for H||c is consistent with that.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** The Pz data with an upper limit on m_c, stated in the main text.
- **Summary:** The deciding Pz data are in a supplement not available here; bulk data are consistent but indirect.

### D-07: Irrep Γ4 and magnetic group P2'1/a

**Claim (verbatim).** "The best results were obtained for the irrep Γ4 , corresponding to the magnetic space group P2′1 /a." (Sec. III C)

**Internal evidence.** Calculation: in P2'1/a, the four equivalent moments give F(0k0), k odd, = 4i*m_b*sin(2*pi*k*y), parallel to Q, so no neutron-visible magnetic intensity for any moments or positions. Fig. 7c plots positive difference intensity at (010) and (030): about 200-250 on the colour bar (about 3% of (110)), with markers larger than seven of the 15 plotted. Nuclear (0k0), k odd, is also extinct. The text says 23 reflections.

**Literature.** Ref. [25] tabulates the same group for Γ4 and notes forbidden nuclear reflections at 15 K [C-001].

**Alternatives.** Noise, multiple scattering or higher-order leakage that did not cancel in the difference; or lower symmetry. No error bars allow a choice. The R factors that decide which irrep fits best are only in the supplement.

**Standard practice.** List intensities with errors and R factors for each irrep (P-14).

**Strongest reading.** Γ4 is the group carried over from earlier work that was used here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; Sec. III C; C-001
- **Would settle it:** Observed intensities with uncertainties at (010), (030) and a table of R factors.
- **Summary:** The R factors are in an unavailable supplement; meanwhile Fig. 7c shows (010) and (030) intensity that this group forbids.

### D-08: Refined moment sizes

**Claim (verbatim).** "The refined Cu moment is reduced to 0.47(1) µB" (Sec. III C, Fig. 8a)

**Internal evidence.** The same paragraph says 0.45-0.9 uB give almost the same reliability factors; the two shown are 0.47(1) and 0.70(1) uB with R_wF2 19 and 14.4.

**Literature.** Ref. [25] gave 0.30 ± 0.15 uB [C-001].

**Alternatives.** Correlation between size and angle, stated by the paper.

**Standard practice.** Quote the range as the uncertainty.

**Strongest reading.** The ordered moment is between about 0.45 and 0.9 uB within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C
- **Would settle it:** A fit with more reflections or spherical polarimetry.
- **Summary:** The paper's own 0.45-0.9 uB degeneracy makes ±0.01 meaningless as a total uncertainty.

### D-09: Collinear P-1 model rejected

**Claim (verbatim).** "Refinement using this model resulted in reliability factors that were significantly worse than that in the models presented in Fig. 8." (Sec. III C)

**Internal evidence.** No number is printed; the model also differs in constraints (AFM-coupled collinear chains).

**Literature.** Not needed.

**Alternatives.** A collinear model with other couplings was not tried.

**Standard practice.** Print R factors.

**Strongest reading.** One constrained collinear model was tried and reported as worse.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** The R factors of that fit.
- **Summary:** No reliability factors are given.

### D-10: Roughly 90 degrees within the chains

**Claim (verbatim).** "all the structures have noncollinear moment arrangement within the chains. Second, the moments are arranged such that the angle between them is close to 90" (Sec. III C; Sec. V)

**Internal evidence.** Only the two 'most symmetric' solutions are shown; what 'all the structures' share rests on material in the supplement. The paper says neither solution is unique (Sec. III C).

**Literature.** Ref. [17] finds FM chains, collinear [C-003]; the paper itself notes the INS model is hard to reconcile with Fig. 8.

**Alternatives.** Collinear chains with a tilted axis; the paper reports its collinear P-1 model as worse, without numbers.

**Standard practice.** Show the solution manifold with R factors.

**Strongest reading.** Two particular noncollinear models can reproduce the data to R_wF2 of 14-19.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Sec. III C
- **Would settle it:** The R factors across the solution set and for the collinear model.
- **Summary:** Rests on the solution set in the unavailable supplement and on a symmetry that two plotted reflections put in question.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Registry changes made in this phase: none
