# Group D: Spin-orbit coupling and the Rashba parameter

Re-read: Sec. III.B p. 9, Fig. 5(c,d,f), Sec. I pp. 2-3, abstract, conclusions.

### D-01: alphaR ~1.2e-12 eV m

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract)

**Internal evidence.** The value comes from l_SO through alphaR = hbar^2/(2 m l_SO). The mass m, the temperature and the thickness used are not stated, and no uncertainty is given (P-3, P-4). Recomputed with m = m_e: l_SO = 11.7 nm (2 K, B_SO = 1.2 T) gives 3.3e-12 eV m; l_SO = 4 nm (11.4 nm film at 12 K) gives 9.5e-12 eV m. The quoted 1.2e-12 eV m is reproduced only with m about 2.7-2.8 m_e and l_SO about 11-12 nm, which matches the 2.8 m0 that [30] borrowed from SrNbO3 [C-001]; the paper does not say so. Across the plotted l_SO (4-12 nm) the same formula spans a factor of three. More fundamentally, l_SO comes from a fit whose magnitude is not a WAL correction (C-06, C-07), so B_SO is not established as a spin-orbit field. "Interfacial" is asserted: the fit is to the conductance of the whole stack (film, interface, substrate; B-07), and nothing attributes the extracted B_SO to the interface.

**Literature.** For STA on insulating LSAT, WAL in units of e^2/(pi h) gave alphaR = 8.8e-13 to 1.7e-12 eV m with m = 2.8 m0 [C-001]; for SNO, ~1e-12 eV m [C-003]. The present number lies in the same range, but that agreement does not validate a fit with alpha ~10^6.

**Alternatives.** (1) The fitted B_SO describes the curvature of a classical magnetoconductance (C-06). (2) Even if WAL were present, Elliott-Yafet relaxation from bulk Ta 5d SOC in a centrosymmetric film would give a short l_SO without any Rashba term (D-02). (3) The channel carrying the signal may be the reduced STO substrate (B-07, E-09), in which case a Ta-derived interfacial SOC is not what is measured. None is excluded.

**Standard practice.** State m*, kF and the temperature; give the uncertainty; identify the spin-relaxation mechanism first (P-26) [C-004, C-003].

**Strongest reading.** Converting the fitted l_SO with an unstated mass near 2.8 m_e gives 1.2e-12 eV m. That is not a measurement of a Rashba parameter at the STA/STO interface.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 9; Fig. 5(c,f); Sec. III.B p. 8; C-001; C-004
- **Would settle it:** a WAL analysis with alpha of order one on a sample whose conducting channel is identified, with m* stated and a tau_SO vs tau_p test.

### D-02: The relation alphaR = hbar^2/(2 m l_SO)

**Claim (verbatim).** "Using the extracted spin-orbit length, we estimated the Rashba coupling parameter (αR) via the relation: αR = ℏ2/(2mlSO)" (p. 9)

**Internal evidence.** The relation assumes D'yakonov-Perel spin relaxation by a Rashba field with a parabolic band; no test of the mechanism is made and m is undefined. The paper offers B_SO "roughly temperature-independent" (p. 8), but Fig. 5(c) shows an eight-fold peak near 12 K for 11.4 nm and a five-fold one for 32.5 nm. Temperature-independence would not distinguish DP from EY in any case.

**Literature.** In LaAlO3/SrTiO3 the Rashba origin was shown by tau_SO being "proportional to the inverse of the elastic scattering time ... a clear signature of the DP mechanism", with EY ruled out [C-004]. In SNO films the same test (tau_so ∝ 1/tau_p) was made before quoting alphaR [C-003]. Neither test is done here.

**Alternatives.** Elliott-Yafet relaxation (tau_SO ∝ tau_p), expected for heavy-atom bulk SOC in cubic STA, is not excluded.

**Strongest reading.** The relation is a standard conversion if the DP Rashba mechanism holds, which is not shown here.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B pp. 8-9; Fig. 5(c); C-004; C-003
- **Would settle it:** tau_SO vs tau_p across samples of different disorder (or gate), with m* stated.

### D-03: Giant Rashba spin splitting at the interface (title)

**Claim (verbatim).** "Giant Rashba-type spin splitting ... at the SrTaO3/SrTiO3 heterointerface" (Title)

**Internal evidence.** No spin splitting is measured directly (no ARPES, no Shubnikov-de Haas beating, no spin-charge conversion). The claim rests entirely on D-01 via C-06 and D-02, and on attributing the signal to the interface, which no measurement does (P-13). The splitting Delta_so = 2 kF alphaR is never computed.

**Literature.** STA on an insulating substrate already gives alphaR ~1e-12 eV m from bulk-film WAL [C-001], so a value of that size in STA/STO would not by itself point to the interface.

**Alternatives.** As in D-01: classical cusp; EY bulk SOC; substrate channel.

**Strongest reading.** Not established; nothing narrower than the title is demonstrated about spin splitting.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06, D-01, D-02
- **Basis:** paper: Sec. III.B pp. 7-9; C-001
- **Would settle it:** an independent measure of spin splitting (ARPES or SdH beating) or a mechanism-resolved WAL analysis on a sample with the channel identified.

### D-04: SNO alphaR = 1.0e-12 eV m [30, 59]

**Check.** [59] reports Rashba parameters "on the order of 1×10-12 eVm" for SNO films [C-003]; [30] (an STA paper) states that its STA values were slightly larger than those for SNO [C-001]. The cited number is supported; the paper's own value being "comparable" inherits D-01's problems, which are judged there.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: "Ranking among the highest reported for oxide heterointerfaces"

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces." (Abstract); Fig. 5(d) caption: "one of the largest interfacial Rashba spin-orbit coupling values reported among oxide interfaces to date".

**Internal evidence.** The paper's own Fig. 5(d), read on its log axis (eV nm): SrTaO3/STO (this work) ~1.2e-3; Al/KTO ~7e-3; EuO/KTO ~8.5e-3; CaZrO3/STO ~1.2e-2; LaAlO3/STO ~2e-3; SrNbO3/STO ~9e-4; SrIrO3/STO ~5e-5. Four of the six other oxide systems plotted lie above this work, one by a factor of ten. It ranks fifth of seven oxides in its own comparison.

**Literature.** CaZrO3/SrTiO3: "the fitted Rashba parameter values were found to be about 12-15 × 10-12 eV*m" [C-006], ten times this work. Oxide heterointerfaces are "on the order of 10-12 -10-11 eVm" [C-003]. STA on LSAT already gave up to 1.7e-12 eV m [C-001].

**Alternatives.** Not applicable; this is a comparison.

**Standard practice.** A ranking should be stated against the benchmarks shown (P-23).

**Strongest reading.** If D-01 stood, the value would be comparable to LaAlO3/STO and to metallic STA and SNO films, and above SrIrO3/STO; it is not among the highest for oxide interfaces.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); C-006; C-003
- **Would settle it:** a restatement of the ranking against the paper's own Fig. 5(d).

### D-06: alphaR exceeds other metallic oxide films

**Claim (verbatim).** "The estimated Rashba parameter (αR ∼ 1.2 × 10−12 eV · m) exceeds values reported in other metallic oxide thin films" (Sec. I)

**Internal evidence.** Fig. 5(d) shows only SNO and SIO as metallic films; it omits [30]'s STA films.

**Literature.** [30], cited elsewhere in the paper, reports for metallic STA films: "The values of αR for our SrTaO3 films ranged from 8.8×10-13 to 1.7×10-12 eV m" [C-001]. 1.2e-12 lies inside that range and below its maximum. SNO films: ~1e-12 eV m [C-003].

**Strongest reading.** If D-01 stood, the value would be comparable to the best metallic oxide films (STA on LSAT, SNO), not above them.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-003; paper: Fig. 5(d)
- **Would settle it:** including [30]'s STA values in the comparison.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-03)
- Registry changes made in this phase: none
