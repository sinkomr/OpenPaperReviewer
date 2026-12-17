# Group C: Chemical potential (La 3d)

### C-01: Systematic La 3d shift

**Check.** Fig. 3a inset, apex positions measured on a 400 dpi crop (+-0.03 eV): the higher-binding-energy member of the La 3d5/2 pair sits at about 837.63 eV (0.89), 837.56 (0.78), 837.48 (0.67) and 837.48 (0.44), a monotonic move to lower binding energy of about 0.15 eV as L/d decreases; 0.44 and 0.67 are not resolved from each other in the inset. The shift is small against the 0.3 eV resolution, so it rests on peak-position fitting, whose model and uncertainty are not stated (P-8, P-23); one sample per L/d. The shifts in the inset (0.07, 0.15, 0.15 eV against 0.89) agree with Fig. 3b (0.075, 0.17, 0.21 eV) within about 0.06 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A monotonic La 3d shift of about 0.15 eV is visible; its fit model and uncertainty are not described.

### C-02: La 3d shift as a direct estimate of the chemical-potential shift

**Internal evidence.** The paper states two assumptions (La valence unchanged; Madelung variations small over this doping range) and does not test either in a two-material stack. The La atoms sit in LCO and LSCO layers, whose core levels are offset by the electrostatic and chemical-potential difference between the layers: [7] [C-009], opened in full, takes about 0.5 eV for the chemical-potential difference between LSCO (x = 0.45) and LCO, and [15] [C-001], opened in full, builds its quantum-well model on a 500 meV LSCO/LCO barrier. The HAXPES signal averages over a stack whose LCO fraction runs from 0.44 to 0.89, so the average La 3d position can move because the layer weights change: 0.5 eV times a 0.45 change in LCO fraction is 0.22 eV, the size of the shift measured (an order-of-magnitude estimate that takes the full 0.5 eV as the La 3d offset between layers, not a potential-profile calculation; neither source gives the offset in the charge-transferred, equilibrated stack, which may be smaller, so a layer-weighting term of up to about the size of the measured shift cannot be excluded and none is modelled).

**Literature.** [28] [C-003] and [29] [C-004] (abstracts only) concern homogeneous LSCO; neither abstract says a core-level shift gives mu in a layered stack. Delta-mu per unit of nominal x is about 1.5, 1.9 and 0.4 eV for x = 0.05 to 0.10, 0.10 to 0.15 and 0.15 to 0.25 (Fig. 3b); the paper makes no comparison with the earlier pattern of small shifts per hole at low doping [C-004].

**Alternatives.** Layer-weighted positions; sample-dependent energy offsets (P-23); surface band bending. A core-level estimate of mu is normally validated on homogeneous reference films (P-6, P-24, P-25); none is shown.

**Strongest reading.** The average La 3d position shifts monotonically by 0.15 to 0.2 eV, a quantity that includes the chemical-potential shift and the changing layer weights.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B pp. 9 to 10; Fig. 3; C-009; C-001; C-003; C-004
- **Would settle it:** the same HAXPES measurement on homogeneous LSCO and LCO films.
- **Summary:** In a two-layer stack the La 3d shift also contains layer-weight changes that could be as large; the method is untested here.

### C-03: Systematic chemical-potential evolution

**Claim (verbatim).** "We observe systematic chemical-potential evolution across the series" (Abstract; Sec. III B)

**Internal evidence.** Fig. 3a, b: the La 3d position moves monotonically with L/d (C-01) and the paper calls the result Delta-mu, with error bars of +-0.03 to 0.035 eV whose origin is not given; Delta-mu is zero at 0.89 by construction. The step between 0.44 and 0.67 (0.04 eV) is within the error bars and not resolved in the zoomed inset. The quantity is relative to one sample.

**Literature.** See C-02: the proxy is not validated for the layered structure [C-009, C-001], the cited homogeneous work does not settle it [C-003, C-004], and the paper does not compare magnitudes per hole with bulk LSCO.

**Alternatives.** Layer weighting (up to about the size of the shift); sample-to-sample energy offsets; with a 0.3 eV resolution and one measurement per sample, a 0.1 eV shift needs a stated fit uncertainty to count.

**Standard practice.** One Delta-mu series on homogeneous LSCO as a reference and a repeat on a second sample set; neither is shown (P-6, P-19, P-23).

**Strongest reading.** The La 3d core level of the average stack moves monotonically to lower binding energy by about 0.15 to 0.2 eV as L/d falls from 0.89 to 0.67 and 0.44; the paper establishes the shift and calls it a chemical-potential shift without separating the layer-weighting contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b; Sec. III B; C-009; C-001
- **Would settle it:** La 3d positions of homogeneous LSCO at x = 0.05 to 0.25 and of LCO, measured in the same session, with the superlattice shifts compared with the layer-weighted sum.
- **Summary:** The shift is measured; calling it the chemical-potential evolution omits an equally large layer-weighting term.

### C-04: Smooth evolution, no pinning

**Internal evidence.** Fig. 3b: Delta-mu rises through 0.075, 0.17 and 0.21 eV (+-0.03 to 0.035) at x = 0.099, 0.149 and 0.252, so the last step (0.04 eV over 0.1 in x) is within the error bars; the three steps are 1.5, 1.9 and 0.4 eV per unit x (reading uncertainty about +-0.5). A flattening at high doping is not excluded by four points with error bars of this size, and it is the opposite of the pattern in the benchmark of [29] [C-004] (abstract). 'Smooth' holds; 'no evidence of pinning' means only that no plateau is resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-004
- **Would settle it:** a denser x series with fit uncertainties.
- **Summary:** Monotonic over four points; the last step is within error, so a plateau is not excluded.

### C-05: Consistent with Nagamoto et al.

**Check.** [28] [C-003] (abstract): the chemical-potential shift shows a downward behaviour at small hole doping and 'the previously considered strong pinning effect in LSCO does not occur'. The paper's 'no pinning' agrees. The 'gradual filling of the dispersive quasiparticle bands' is not in the part read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work reports no strong pinning; the extra phrase could not be checked.

### C-06: The chemical potential has crossed into the second subband

**Claim (verbatim).** "We find that the Δμ values for the AHTS with L/d = 0.67 and 0.78 lie above EL , indicating that µ has crossed into the second subband, whereas the L/d = 0.44 sample remains below this threshold." (Sec. III B; Summary)

**Internal evidence.** Fig. 3b: the measured Delta-mu and the calculated E_L are each plotted relative to their own value at L/d = 0.89, where each is zero by construction. Read from the plot: Delta-mu = 0.21, 0.17, 0.075, 0.00 eV and E_L = 0.255, 0.095, 0.03, 0 eV at L/d = 0.44, 0.67, 0.78, 0.89 (+-0.01 eV on symbols; bars +-0.03, +-0.03, +-0.035, +-0.03). The differences Delta-mu minus E_L are -0.045 (0.44), +0.075 (0.67), +0.045 (0.78) and 0: 1.5 sigma below, 2.5 sigma above and 1.3 sigma above the bars. Whether mu is above or below the true second-subband bottom depends on mu minus E_L at 0.89, which is not measured or stated: an offset of -0.075 eV puts 0.67 exactly at threshold and -0.1 eV puts both below it. The Lifshitz parameter is (mu - E_L)/omega_0 with omega_0 = 60 meV [C-001], so offsets and bars are of the order of omega_0 and the test has no more resolution than the effect.

**Literature.** [15] [C-001], opened in full: the Lifshitz parameter is defined with an absolute mu and E_L; the calculation is for d = 3 nm and the model assumes a 500 meV barrier; no measured core-level shift is compared with E_L there. The Fig. 3 caption states that E_L is "referenced to the EL of L/d = 0.89" and that Delta-mu uses "the L/d = 0.89 sample as the reference"; nowhere does the paper state or justify mu = E_L at 0.89. The paper says E_L is "for a nominal superlattice period of 2.97 nm" and "reproduced with permission from Bianconi et al. [16]"; [16] [C-002] was read as abstract only, so the E_L curve itself and its zero could not be checked. The first author of [16] is Logvenov.

**Alternatives.** (a) The unknown offset at 0.89 (above). (b) Delta-mu contains layer-weighting (C-02, C-03), up to about the size of the shift. (c) The XRD period is about 2.5 to 2.7 nm (A-04) rather than 2.97 nm; confinement energies scale roughly as 1/d^2 at fixed L/d, so E_L for the actual period can differ by tens of percent from the curve used. (d) The step between 0.44 and 0.67 (about 0.04 eV) is within the bars (and about zero in the inset), so 'below' for 0.44 rests on a 1.5 sigma difference.

**Standard practice.** Second-subband occupation is normally shown by a spectral or transport signature (a second Fermi surface in ARPES, quantum oscillations) or by mu and E_L calculated on one energy scale with uncertainty. None is offered (P-11, P-24, P-33).

**Strongest reading.** Taking Delta-mu and E_L to coincide at L/d = 0.89 as an assumption, the measured shift of the 0.67 sample exceeds the calculated E_L shift by 0.075 +- 0.03 eV; the 0.78 value does not differ significantly (0.045 +- 0.035 eV); the 0.44 value is 0.045 +- 0.03 eV below. No crossing is shown without the offset at 0.89.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Sec. III B p. 10; Sec. II p. 4 (period); C-001; C-009
- **Would settle it:** an independent measurement of mu minus E_L at one L/d (for example ARPES or tunnelling resolving the second-subband bottom), or the calculation of mu(L/d) and E_L(L/d) for the actual period on a single energy scale with uncertainties.
- **Summary:** Both curves are zeroed at L/d = 0.89, so 'above E_L' rests on an unmeasured offset and on differences of 1 to 2.5 sigma.

### C-07: What BPV predicts for second-subband occupation

**Internal evidence.** No equation or figure; Secs. III C to III E are where the paper expects to find the consequences.

**Literature.** The full text of [15] [C-001] gives a DOS peak at the Lifshitz transition, an extended VHS and Tc amplification. A text search of that full text finds no statement on core-level screening, Cu 2p, orbital polarization or dichroism (the word 'orbital' does not occur and 'screening' does not occur), so the predictions that second-subband occupation 'strengthens screening channels and increases orbital polarization' are not in the source the paper rests on; [16] [C-002] was read as abstract only.

**Alternatives.** The paper's own inference from the theory; no source is cited at this sentence.

**Strongest reading.** BPV predicts an enhanced DOS near the Lifshitz transition; screening and orbital-polarization predictions are the paper's extension.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B p. 10; C-001
- **Would settle it:** the calculated Cu 2p screening and Cu L-edge dichroism for the BPV model, or a citation to where they are calculated.
- **Summary:** The DOS prediction is in the cited theory; the screening and orbital-polarization predictions are not found there.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-07
- Registry changes made in this phase: none
