# Group B: EPR decomposition and identification of the centers

### B-01: annealing enhances the EPR response

**Check.** Fig. 1 scale factors are x329 (initial), x19 (N2), x17.6 (air) and x1 (H2). [5] gives similar ratios (0.003:0.06:1, against 1/329 = 0.003 and 1/19 = 0.053 here) for the initial, N2 and H2 samples (C-001). The factors compare peak-to-peak amplitudes of lines of different width, so they are not spin ratios, and the caption disclaims quantitative comparison. Even so, a factor of 17 to 19 in amplitude between the initial and the N2 or air spectra of similar linewidth (0.6-0.8 mT, per [5]) means a large increase in signal. Volume equality (A-02) is asserted, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1 scale factors imply an amplitude gain of about 17-19 for N2 or air against the initial powder, consistent with [5]; not a spin count.

### B-02: initial powder resembles the N2 sample

**Check.** Fig. 1a is a broad, noisy line (peak near 342.3 mT, trough near 343.7 mT, ± 0.1) at x329; Fig. 1b has resolved features between 342 and 344 mT. Both are broad lines in the same field window, and [5] decomposes both into the same two components (C-001). "Overall similar" is a judgement on a noisy trace, and the paper itself says the signal cannot be decomposed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both traces are broad lines in the same window and [5] fits both with the same two components; similarity is judged on a noisy x329 trace.

### B-03: the additional low-temperature component depends on the atmosphere

**Claim (verbatim).** "although Zni and VO+-related centers are common to both air- and N2-annealed samples, the additional low-temperature donor-related component depends on the annealing atmosphere" (Sec. 3, p. 6)

**Internal evidence.** Table 1 (read at 300 dpi). Common centers: V_O+ g = 1.9597(5) (air) and 1.9605(5) (N2), a difference of 8e-4 against a combined uncertainty of about 7e-4; Zn_i g_av = 1.9580 and 1.9575. For the "additional" component: H_i (air) g_perp, g_par, g_av = 1.9553, 1.9566, 1.9557; shallow donor (N2) = 1.9560, 1.9540, 1.9553. The g_av values differ by 4e-4 and g_perp by 7e-4, both within the stated uncertainty. The two differ only in the sign of the anisotropy (g_par above g_perp for "H_i", below for "shallow donor", a difference in g_par of 2.6e-3, equal to 0.46 mT at 343 mT). In [5] the two labels were also separated by lineshape (Gaussian about 0.2 mT for H_i, Lorentzian about 0.1 mT for the shallow donor) (C-001). The paper under review gives no linewidth for any component and no lineshape type per component (Sec. 2 says only that Lorentzian and Voigt components were used), so the distinguishing feature is not shown for these samples. Fig. 3 (5 K) shows the "shallow donor" (N2, magenta) and "H_i" (air, orange) components with zero crossings near 343.05 (N2) and 343.2 mT (air), and peak-to-trough widths of about 0.55 mT in both (± 0.1 mT, read from the plot); [5] reports 0.6-0.8 mT for the N2 sample's components and 0.1-0.2 mT for I3 and I4 in the H2 sample. Both components vanish by 40-50 K (Fig. 4). The paper also gives no spectrum from a sample of each atmosphere in which the component is absent.

**Literature.** [5] separates I3 and I4 in the H2 sample, where all four centers coexist and linewidths are listed (C-001). Ref. [9] identifies its H donor by ENDOR, not by g (C-002).

**Alternatives.** The same low-temperature donor center in both samples, fitted with different anisotropy because of the different overlap with the neighbouring components (the shape of the Zn_i and V_O+ lines differs between samples, Fig. 3). Different centers in the two samples. The paper's data do not discriminate.

**Standard practice.** Two centers are called distinct when their parameters differ by more than the uncertainty on a fit constrained by independent information (linewidth, lineshape, hyperfine, power saturation, microwave frequency) (P-26, P-27, P-28). Only the g_par difference qualifies, and its uncertainty comes from a decomposition with no reported uncertainty analysis.

**Strongest reading.** Both annealed samples contain a Zn_i-like and a V_O+-like component and one further component that disappears by 40-50 K, with g_av about 1.9553-1.9557. That the further component is a different center in the two samples is not shown by g_av, which is the same within the stated uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-04
- **Basis:** paper: Table 1, p. 8; Fig. 3, p. 7; C-001
- **Would settle it:** linewidths, lineshapes and fit uncertainties for the two "additional" components, and a multi-frequency (for example W-band) or power-saturation measurement on both samples.
- **Summary:** A third component exists in both samples, but its g_av is the same within the stated uncertainty and no linewidth is given and no lineshape type per component; "depends on the atmosphere" is not shown.

### B-04: assignment by comparison with [5]

**Claim (verbatim).** "The resolved components were assigned by comparing their g-factor values and spectral characteristics with those previously identified in H2-annealed ZnO microparticles [5]" (Sec. 3, p. 6)

**Internal evidence.** The comparison is shown for g only (Table 1). "Spectral characteristics" are not tabulated for the present samples. Differences from [5]: V_O+ in air 1.9597 against 1.9623 in H2, a difference of 2.6e-3, 3.7 times the combined stated uncertainty (about 7e-4) and equal to 0.46 mT. Zn_i g_par differs by 1.0e-3 to 1.7e-3 (1.9581 H2, 1.9598 air, 1.9591 N2), also beyond the combined stated uncertainty. That is, the "same" center changes by more than the quoted error from sample to sample, which either means the uncertainty is understated or that the centers are not identical.

**Literature.** [5] says that the assignment of EPR lines at g about 1.955-1.964 "remains unclear and is still under debate" and that its V_O+ label for I1 rests on a theoretical prediction plus coexistence at 80 K, while I4 is "tentatively" attributed (C-001). The present paper treats the labels as settled. For the H donor, [9] identifies it by ENDOR (C-002); for Zn_i, the earlier work cited in [5] used ODMR in irradiated crystals and, for powder, EPR with PL (Sann et al., C-005, abstract only). None of these independent checks is made on the present samples.

**Alternatives.** The components are the same spectral features as in [5] but with chemical identities different from the labels, for example a donor in the surface layer, an impurity donor (Al, Ga) or conduction-electron lines of different widths, which [5] itself lists as the other literature view for g about 1.96 (C-001).

**Standard practice.** An assignment inherited from earlier work is stated as "labelled as in [5]" unless new evidence is added (P-27, P-13).

**Strongest reading.** The present components have g-values close to the components labelled I1-I4 in [5] and are named after them. The identity of those labels is as tentative as in [5].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 8; C-001
- **Would settle it:** an independent identification, for example ENDOR or W-band EPR of the components, or hydrogen content before and after the anneal.
- **Summary:** g-values match the labels in [5] only roughly and without new identifying evidence; [5] itself calls the assignments debated or tentative.

### B-05: N2 produces Zn_i, V_O+, shallow donor; air produces Zn_i, V_O+, H_i

**Claim (verbatim).** "EPR spectral simulations have shown that N2 annealing produces Zni, VO+, and shallow-donor centers, whereas Zni, VO+, and Hi-related centers are observed after annealing the ZnO microparticles in an air atmosphere." (Abstract)

**Internal evidence.** Fig. 3 shows good simulation fits at 5 K and 50 K, with three components at 5 K in each sample. A good sum curve from three adjustable components, with no stated uncertainties, does not show that three is the right number or that the labels are right. For N2, the paper's own earlier study, which reports the N2-annealed sample at 5 K, found two components, I2 (Zn_i) and I4 (shallow donor), and no V_O+ (C-001). The Fig. 1 scale factors (x329, x19) are close to the ratios reported there (0.003 and 0.06), and the Q at 295 K (1300 and 8000) equals the values reported there, so the data may be the same; the paper does not say. In the present Fig. 3 the V_O+ component dominates the N2 spectrum at 5 K (the green curve reaches nearly the height of the experimental maximum, read from the plot). "Produces" implies a creation by the anneal: the initial powder has a 17-19 times weaker signal (B-01), but no decomposition of it is given (B-08).

**Literature.** C-001 (see above). Janotti and Van de Walle: Zn_i is a shallow donor with high formation energy in n-type ZnO and a migration barrier as low as 0.57 eV (C-003, abstract), which sets the expectation that Zn_i is mobile and not obviously stable after 30 min at 1000 °C in air; the paper does not discuss this. [5] interprets the V_O+ label with the argument that Zn_i is stabilised by V_O.

**Alternatives.** A different number of components (two in [5] for N2); the same donor in both samples (B-03); V_O+ replaced by another isotropic line near g = 1.96, which [5] lists as conduction electrons from shallow-donor ionisation. The paper tests none by a measurement (P-8). No independent measure of H, V_O or Zn_i content exists in the paper (P-13).

**Standard practice.** Identification of a point defect by EPR normally rests on hyperfine structure, a calibrated g-tensor and a link to the preparation, with the decomposition shown to be unique (P-26, P-27).

**Strongest reading.** Annealing in N2 and in air produces EPR spectra that can each be fitted with three components having g-values near those labelled V_O+, Zn_i and a low-temperature donor in [5]. The chemical identities, and the contrast between "shallow donor" (N2) and "H_i" (air), are not established by this paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-03, B-04
- **Basis:** paper: Table 1, p. 8; Fig. 3, p. 7; C-001
- **Would settle it:** a hyperfine (ENDOR) or multi-frequency measurement on the N2 and air samples, plus a statement of whether the N2 data are those of [5] and why the decomposition differs.
- **Summary:** Spectra fit with three labelled components, but the labels are inherited, B-03 and B-04 are only partly supported, and [5] fitted its N2 spectrum with two components and no V_O+.

### B-06: Table 1 g-values

**Claim (verbatim).** "Table 1. Spin-Hamiltonian parameters of the paramagnetic centers observed in ZnO microparticles annealed in air and N2 atmospheres, compared with those previously reported for H2-annealed ZnO microparticles [5]." (Table 1, p. 8)

**Internal evidence.** All g-values carry "(5)", read as ±0.0005, with no statement of its origin; the microwave frequency is given only as "about 9.4 GHz". The DPPH marker (g = 2.0036) is mentioned, not described. An uncertainty of 5e-4 in g at 343 mT is 0.09 mT, small against linewidths of 0.5-1 mT, so it must come from the fit; the fit has no reported uncertainty analysis. The temperature of determination is not given. Recomputed g_av = (2 g_perp + g_par)/3 agrees with the table within 1e-4 for 9 of 11 rows; Zn_i air gives 1.95793 (table 1.9580) and H_i in H2 gives 1.95597 (table 1.9559), differences of 1e-4, inside the stated uncertainty. The V_O+ values vary by 2.6e-3 across samples (B-04).

**Literature.** The H2 rows are copied from [5] and agree with its text (C-001).

**Alternatives.** Not applicable beyond B-04.

**Standard practice.** g-values to four decimals need a measured frequency and field calibration and a stated way of obtaining the uncertainty (P-3, P-5, P-28).

**Strongest reading.** The g-values are the fitted values, accurate to about 1e-3 once the sample-to-sample variation is counted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the measured microwave frequency, the field calibration and the derivation of the quoted uncertainty.
- **Summary:** Internally consistent to 1e-4, but the (5) uncertainty is not derived and the V_O+ values differ across samples by more than it.

### B-07: donor-related defects correlate with n-type conductivity [5]

**Check.** [5] (full text, C-001) reports four donor-like centers in an H2-annealed sample and a microwave conductivity extracted from the cavity Q, and states that the centers are "responsible for the conduction process" in 5-80 K. The "correlation" in [5] is a qualitative match between the presence of centers and a lower Q (high conductivity in H2, lower in N2, very low in the initial powder), from three samples, not a measured correlation. For an introductory sentence that says "correlate", this is a fair reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [5] pairs the presence of donor-like EPR centers with higher microwave conductivity across three samples, which supports "correlate" in this introductory use.

### B-08: initial powder "Zn_i and V_O+ likely present"

**Claim (verbatim).** "Zni and VO+ likely present; individual components not reliably resolved" (Table 2, p. 11)

**Internal evidence.** The text says the weak signal "prevents reliable decomposition into individual components" (p. 5). Fig. 1a has a broad noisy line at x329. No decomposition or g-value for the initial powder is shown, so "Zn_i and V_O+ likely" has no data behind it. [5] decomposed the same type of sample and found Zn_i (I2) and the shallow donor (I4), not V_O+ (C-001).

**Alternatives.** The initial spectrum could contain the shallow-donor line instead of V_O+, as [5] reports.

**Standard practice.** A table entry should state what was measured; a "likely" for a component that was not resolved is a guess (P-6).

**Strongest reading.** The initial powder has a weak broad EPR signal similar to the N2 spectrum (B-02); its components are not known from this paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a decomposition of the initial spectrum with component g-values, or a high-power or longer-averaged spectrum of the initial powder.
- **Summary:** No decomposition is shown for the initial powder, and [5] found Zn_i and shallow donor, not V_O+, in the initial sample.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (B-01, B-02, B-07 Supported; B-03, B-04, B-05, B-06 Partially Supported; B-08 Unsupported)
- Claims that other groups depend on: B-03, B-04, B-05 (C-02, D-03, E-04, F-01)
- Registry changes made in this phase: none
