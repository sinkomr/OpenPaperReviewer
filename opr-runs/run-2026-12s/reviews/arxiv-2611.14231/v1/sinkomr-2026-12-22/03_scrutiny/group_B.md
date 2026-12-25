# Group B: Oxygen chemistry (XPS)

### B-01: the 527 eV peak as a Kα3,4 satellite

**Claim (verbatim).** "with additional peak positioned at 527 ± 0.5 eV occurred because of characteristic of a residual X-ray satellite associated with minor Kα3,4 emission lines that are not fully suppressed by the monochromator" (p. 7)

**Internal evidence.** Satellite/lattice area ratios from Figs. 3 and S8: 860 °C 0.14, 840 °C 0.25, 880 °C 0.35, 0.5 h 0.52, 830 °C 1.02. A satellite made by the X-ray source is a second copy of each photoelectron line, so its area relative to the parent line cannot depend on the sample. The source is stated to be monochromated (SI S9).

**Literature.** Nichols et al. [C-004]: abstract concerns band gaps of organosilicates and does not settle the citation. SI also attributes a peak near 525 eV to plasmon loss and adsorbed O2, which would lie at higher, not lower, binding energy (recollection, not used).

**Alternatives.** Differential charging, a second oxygen species, or a calibration or background problem; none is tested.

**Standard practice.** Fit constraints and a check of the same satellite on other core levels (P-7).

**Strongest reading.** There is intensity near 526-527 eV of unknown origin.

**Defence pass (Phase 7).** SI S9 also mentions plasmon loss and adsorbed O2 for a peak near 525 eV; that does not rescue the main text's source-satellite assignment, and the peak stays unexplained while entering every lattice fraction. Severity kept.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a,b, S8; SI S9
- **Would settle it:** Spectra of an insulating or reference oxide on the same instrument, and C 1s and Bi 4f checked for the same ghost.
- **Summary:** A source satellite cannot vary sevenfold relative to its parent line.

### B-02: non-monotonic lattice-oxygen fraction with temperature

**Claim (verbatim).** "The lattice oxygen fraction exhibits a non-monotonic dependence on both annealing temperature ... peaking near optimal growth conditions" (p. 7, Fig. 3c(i))

**Internal evidence.** Fig. 3(c)(i): 45.4, 51.5, 68.8, 87.7, 56.9, 68.4 % at 830-880 °C. These fractions include the unexplained 527 eV peak in the denominator. Recomputed as lattice/(lattice + Ox/OH): 85, 59, 85, 100, 71, 90 % (my reading of S8 labels). The 860 °C maximum survives; the ordering of 830, 850 and 880 °C changes and 830 °C, a non-superconducting film with no crystalline BSCCO, equals 850 °C. One spectrum per condition, no uncertainty; the text itself says Ox and OH overlap.

**Literature.** No outside source needed.

**Alternatives.** Adventitious hydroxyl, carbonate, Ar+ damage (B-06), or signal from SrTiO3 and secondary phases; no control excludes them (P-5, P-8).

**Standard practice.** XPS O 1s shares report surface chemical environments, not oxygen content δ (P-8, unverified judgement).

**Strongest reading.** The fitted O 1s shape differs between films, with the smallest high-energy shoulder at 860 °C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S8; calculation
- **Would settle it:** Bulk-sensitive oxygen measurement, or unetched and replicated XPS with fixed fit constraints.
- **Summary:** A surface fit fraction peaks at 860 °C, but its trend depends on an unexplained peak and is not oxygen content.

### B-03: oxygen loss at high temperature or long time

**Claim (verbatim).** "At higher temperatures or prolonged annealing, reduced lattice oxygen reflects oxygen loss and compositional instability" (p. 7)

**Internal evidence.** Duration data stop at 3 h (0.5, 1, 2, 3 h: 62, 70, 63 or 69, 88 %), with the maximum at the last point. No XPS at 4 or 5 h exists, so 'prolonged annealing' reduced lattice oxygen is not shown. In temperature, 880 °C is higher than 870 °C. The 2 h fit reads 63.39 % in Fig. 3(b) and 69.39 % in Fig. S9.

**Literature.** No outside source.

**Alternatives.** Surface and etch effects as in B-02.

**Standard practice.** Data over the stated range (P-13).

**Strongest reading.** The fitted fraction is lower at 870 and 880 °C than at 860 °C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c, S9
- **Would settle it:** O 1s or a bulk oxygen measure for 4 and 5 h films.
- **Summary:** There are no spectra for prolonged annealing, and a surface fraction does not show oxygen loss.

### B-04: oxygen incorporation governs ordering

**Check.** The claim rests on two quantities peaking at 860 °C/3 h. Over time they do not track: FWHM at 0.5 h equals that at 3 h while the O fraction differs by 25 points (Table S2, Fig. 3c). No variable is changed independently (P-6).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3c, Table S2
- **Would settle it:** Change oxygen content at fixed structure, for example low-temperature O2/vacuum post-anneals.
- **Summary:** A shared optimum is not causation, and the time series does not even correlate.

### B-05: ordering within CuO2 planes

**Check.** The defect share is the arithmetic complement of the lattice share once the satellite is fixed, so it adds no information. An O 1s surface fit is not specific to CuO2 planes (P-19).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3
- **Would settle it:** A plane-sensitive probe.
- **Summary:** Plane-specific ordering is not probed by this measurement.

### B-06: Ar+ etch enables accurate analysis

**Claim (verbatim).** "surface depth profiling was carried out using Ar+ ion etching for 30 s to a depth of ∼ 7 nm to remove the native surface oxide layer and enable accurate analysis of the underlying film." (SI S9, p. 10)

**Internal evidence.** After etching, Bi 4f fits give 30-33 % Bi0 (metal) for 840-880 °C (27-38 % for the 1 and 2 h films), and Cu 2p fits give 54-87 % Cu+ for 840-880 °C (up to 93 % at 1 h; 860 °C: 86.8 %, mean valence 1.13). A hole-doped cuprate with p = 0.16 has nominal Cu valence about 2.16.

**Literature.** Ar+ sputtering of Bi-2212 has been reported to disrupt Bi-O bonds and change Bi valency [C-008, abstract].

**Alternatives.** Ion-beam reduction of the surface explains Bi0 and Cu+; the paper does not test it.

**Standard practice.** Compare unetched with etched spectra, or cleave/cluster-ion clean (P-5, P-19).

**Strongest reading.** Etching removes adventitious surface material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S8, S9; C-008
- **Would settle it:** Spectra before and after etching.
- **Summary:** The fitted Bi and Cu states show a reduced surface unlike the superconducting film.

### B-07: Bi and Cu binding energies

**Claim (verbatim).** "The Bi 4f5/2 state comprises Bi (0), Bi (3+), and Bi (5+) states with binding energies of 155.2 ± 0.5 eV, 156.4 ± 0.5 eV, and 157.2 ± 0.5 eV, respectively." (SI S9, p. 10)

**Internal evidence.** SI S9 puts Bi 4f5/2 components at 155.2-157.2 eV and Cu 2p3/2 components at 931-933.2 eV; the measured Cu maximum is at 930.2-930.7 eV. 4f5/2 is the higher-binding member of the Bi 4f doublet, several eV above 4f7/2.

**Literature.** In Bi-based cuprate, Bi 4f7/2 is 158.5 eV and Cu 2p3/2 933.2 eV [C-009]. So 4f5/2 would be near 164 eV, about 8 eV above the value given.

**Alternatives.** Charge over-correction or a mis-set energy scale; the Cu shift of about 3 eV and a Bi shift of a few eV point that way.

**Standard practice.** State the C 1s position and show full Bi 4f doublet and Cu satellites (P-4, P-18).

**Strongest reading.** The spectra contain Bi and Cu signals.

**Defence pass (Phase 7).** The authors could say 4f5/2 is a slip for 4f7/2. The Bi 3+ component (156.4 eV) would then still be about 2 eV below 158.5 eV, and Cu 2p3/2 (930.2 eV) about 3 eV below 933.2 eV, so the energy scale would still need correcting. The comparison source is a Pb-containing Bi-2223 sample. Verdict and severity kept.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-009; paper: SI S9, Figs. S8, S9
- **Would settle it:** Survey spectrum with C 1s and both Bi 4f components.
- **Summary:** Stated Bi 4f5/2 and Cu 2p energies are inconsistent with reported Bi-cuprate values, so the valence assignments are not reliable.

### B-08: lattice oxygen governs hole doping

**Claim (verbatim).** "X-ray diffraction, electron microscopy, and X-ray photoemission spectroscopy reveal a non-monotonic evolution of lattice oxygen, which governs hole doping in the CuO2 planes" (Abstract)

**Internal evidence.** The paper has no measurement of hole density or oxygen content: p is computed from Tc (SI S12, which says so) and the O 1s fraction is a surface fit (B-02). No plot or correlation of O fraction with p or Tc is given; 0.5 h (62 %, Tc = 0) and 1 h (70 %, 48 K) versus 880 °C (68 %, 49 K) and 870 °C (57 %, 63 K) show no consistent ordering.

**Literature.** That excess oxygen dopes Bi-2212 is established in the field; it does not show that it did so here.

**Alternatives.** Phase fraction, grain connectivity, cation loss and disorder all change with annealing and affect Tc; the paper's own p. 9 lists them.

**Standard practice.** Independent carrier or oxygen measure, such as Hall effect or post-anneal at fixed structure (P-20).

**Strongest reading.** Tc and the fitted O 1s shape both change with annealing conditions.

**Defence pass (Phase 7).** SI S12 says p was not measured, and pp. 8-9 say the Tc trend cannot be reduced to oxygen content and that intrinsic doping dependence needs further work. The abstract and the conclusions (p. 12) assert the oxygen-doping mechanism regardless, so the stated limitation does not cap the severity. Critical kept.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 3c, SI S12
- **Would settle it:** Hall-effect carrier density or controlled oxygen post-anneals on one film.
- **Summary:** Neither oxygen content nor doping is measured, and the two proxies do not track.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-08
- Registry changes made in this phase: none
