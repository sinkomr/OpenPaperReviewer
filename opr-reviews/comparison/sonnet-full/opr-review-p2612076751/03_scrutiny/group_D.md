# Phase 3: Group D, Optical response

### D-01: Plasma edge and Drude response

**Check.** Fig. 4(a): R falls from about 0.8 to 0.4 by 400 cm^-1 with a loss-function peak that moves from about 230 to 278 cm^-1 on cooling: a free-carrier plasma edge. The Drude term itself comes from a Drude-Lorentz fit with a broad low-energy Lorentzian (L1), so the Drude parameters carry model dependence (D-14), but the plasma edge is model-independent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Consistency with transport

**Claim (verbatim).** "a Drude response, consistent with the bulk electrical transport data" (Abstract; Sec. III.D, Fig. 5(a))

**Internal evidence.** Fig. 5(a): optical sigma_dc is 0.162, 0.133 and 0.128 x 10^3 S/cm at 295 K, 5 K and 35 K; transport gives 0.22, 0.149 and 0.119. The optical value is 26 % below transport at 295 K and about 11 % below at 5 K, and the transport curve falls by 46 % from 300 to 35 K against 21 % for the optical one. Eq. (3) with the Fig. 5(b) parameters reproduces the optical sigma_dc (I get 164 S/cm at 295 K from 150 meV and 150 cm^-1; 133 S/cm at 5 K), so the optical analysis is internally consistent. The paper itself says the temperature dependence and minimum are 'more pronounced in the transport data'. A single Drude component is used although Hall shows at least two carrier types; the optical gamma of about 265 cm^-1 at 5 K implies a mobility of about 250 cm2/Vs (using m* of about 0.14 m_e from the Hall density and the optical plasma frequency, computed in 07_verification.md), against Hall mobilities of 700-4600 cm2/Vs at 2 K. At 120 K the optical and Hall mobilities agree (about 610 vs 670 cm2/Vs).

**Literature.** None needed.

**Alternatives.** Different sampled volumes and a different crystal face (optical beam on a polished ab surface, transport on a (001) surface); low-frequency extrapolation in KK; single-Drude simplification of a multiband response.

**Standard practice.** Card T-OPTICAL-SPECTROSCOPY items 3, 4 and 8: tie the low-frequency extension to dc resistivity; show sensitivity to extrapolations and component choices. Not shown.

**Strongest reading.** The optical Drude parameters give a dc conductivity of the right order, with a weaker temperature dependence than transport, and agree with Hall at 120 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Sec. III.D text on the 35 K minimum
- **Would settle it:** Optical analysis with the low-frequency KK extension fixed to the measured dc resistivity and with two Drude terms, showing how gamma and wp change.

### D-03: Screened plasma frequency values

**Check.** Fig. 5(b) (right axis) gives 28.5 and 34.5 meV, i.e. 230 and 278 cm^-1 (1 meV = 8.066 cm^-1). The loss-function peak in the inset sits at about 230 and 270 cm^-1. Consistent, with Fig. 5(b) error bars of about 0.5 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Phonon modes

**Claim (verbatim).** "Additionally, two phonon modes are observable at around 130 - 150 cm−1, in agreement with the infrared-active phonon modes characteristic for members of the halfHeusler family, such as GdPtBi [45–47]." (Sec. III.D, p. 5-6; Fig. 4)

**Internal evidence.** Fig. 4(a) shows two sharp features near 130 and 150 cm^-1 on the steep low-frequency side of the edge; the lower limit of the measured range is 130 cm^-1, so the lower mode sits at the edge of the data. Fig. 4(b) shows both in sigma1.

**Literature.** [46] reports phonons at about 140 (strong) and 115 cm^-1 (weak) in GdPtBi and says group analysis predicts two IR-active modes for the half-Heusler structure [C-001]. [45] and [47] concern the NiTiSn-type half-Heusler compounds; I reached only the abstract of [47] and not [45] [C-012].

**Alternatives.** None needed.

**Standard practice.** Mode frequencies without fit uncertainties; acceptable here.

**Strongest reading.** Two weak IR-active modes are observed near 130 and 150 cm^-1, in line with the two modes expected for the HH structure and with GdPtBi.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a),(b); C-001

### D-05: Eq. 3 accounts for sigma_dc

**Check.** Eq. (3) with Fig. 5(b) parameters reproduces the optical sigma_dc (164 S/cm at 295 K; 133 S/cm at 5 K, against 162 and 133 plotted). It does not reproduce transport quantitatively: the 35 K minimum is 0.128 vs 0.119, the 295 K value 0.162 vs 0.22. 'Accounts for the characteristic dependence' holds for the sign of the trend only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(a),(b); Eq. 3

### D-06: No linear sigma1

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy" (Abstract; Sec. III.D, p. 6; Fig. 4(b))

**Internal evidence.** In the 5 K inset of Fig. 4(b), sigma1 between 130 and 2000 cm^-1 is nearly flat at 0.1-0.15 x 10^3 S/cm, built from the Drude term (D1), a broad low-energy Lorentzian (L1) and two phonons; no power law is fitted or tested. The sentence is a statement about what is visible, and as written ('clear') it holds. The accessible range starts at 130 cm^-1 (phonons at 130-150 cm^-1), while [46] used 20-800 cm^-1.

**Literature.** [46] found linear sigma1 from 50 to 800 cm^-1 for T <= 50 K [C-001]; the linear regime was visible because the Drude term of GdPtBi is narrow and weak at low T. In DyPtSb the Drude term is broad (gamma of about 265 cm^-1, wp of about 1450 cm^-1) and covers the same range.

**Alternatives.** A broad Drude tail plus L1 masking an interband term; Pauli blocking by a Fermi level above the nodes; not an absence of band crossings.

**Standard practice.** P-31, P-33: show sigma1 after subtracting the Drude part, with sensitivity to the fit model and to the KK low-frequency extension.

**Strongest reading.** The measured sigma1 shows no feature identified as linear in frequency in 130-2000 cm^-1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) and inset; C-001

### D-07: No triple-point crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6)

**Internal evidence.** The inference needs the interband part to be resolvable. In [46] the linear sigma1 is clear for T <= 50 K where the Drude term is almost gone; the paper's own 5 K Drude term (gamma 265 cm^-1, wp 180 meV) is broad and strong, and L1 absorbs the 'spectral width in the broad low-energy to MIR region'. The paper's own calculations give a CBM 'formed by ideally linear bands' (Sec. IV), and with GGA a zero-gap inverted structure (Fig. S7a); whether DyPtSb has linear crossings thus depends on the functional, and the optical data cannot arbitrate between them.

**Literature.** [46]: linear sigma1 arises from transitions near triple points but 'other band structures may also provide similar sigma1', i.e. linear sigma1 is neither required nor unique [C-001]. [46] used a Fermi level close to the nodes at low density (about 6e17 cm^-3).

**Alternatives.** Fermi level well above the nodes (Pauli blocking); broad Drude masking; magnetic scattering; Dy 4f moments changing band structure (paramagnetic state).

**Standard practice.** Card CL-TOPOLOGICAL-SEMIMETALS item 1 asks for the position of nodes relative to the Fermi level in the samples measured: not shown.

**Strongest reading.** The data give no positive optical evidence of triple-point crossings in the accessible range; they do not exclude them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4(b) inset, Sec. IV (linear CBM; Fig. S7a); C-001
- **Would settle it:** Optical conductivity to below 50 cm^-1 on a sample with weaker Drude scattering, with the Drude term subtracted and a calculated interband sigma1 for the actual Fermi level.

### D-08: No Dirac/Weyl scaling of wp

**Claim (verbatim).** "In contrast, DyPtSb does not exhibit this characteristic Dirac/Weyl-semimetal scaling, since ωp decreases upon warming." (Sec. III.D, p. 8; Fig. 5(b))

**Internal evidence.** Fig. 5(b): wp falls from about 180 meV at 5 K to 150 meV at 295 K, so the observation (wp^2 does not rise as T^2) is correct. The paper does not give carrier-density or mass values from Eq. (4) and does not fit W_D(T).

**Literature.** [56] (Na3Bi thin film) says n + p goes as T^3 for T above the Fermi temperature, 'where the carrier density is dominated by thermal activation' [C-003]; so the scaling applies to intrinsic-like Dirac systems at T above T_F. [51] (Cd3As2 film) reports Drude weight 'quadratic temperature dependence' with temperature [C-004]. [52] (TaAs) reports that Omega_p 'decreases slowly as the temperature is lowered' and T^2 for the scattering rate, not for the Drude weight [C-005]. [57]-[59] were not opened.

**Alternatives.** For a doped Dirac or Weyl semimetal with E_F much larger than k_B T, n is T-independent; temperature dependence of m*, chemical potential and lattice contraction are other drivers [C-005].

**Standard practice.** The comparison is meaningful only if E_F is near the node; the paper does not show this for DyPtSb (carriers of order 1e18 cm^-3).

**Strongest reading.** wp of DyPtSb decreases with T, unlike the increase seen in the thermally excited regime of Cd3As2 and TaAs; this alone does not exclude Dirac-like bands with a Fermi level above the nodes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-003; C-004; C-005

### D-09: Against a dominant Dirac contribution

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp, and the multiband Hall response argue against a dominant massless-Dirac contribution." (Sec. III.D, p. 8)

**Internal evidence.** The three arguments are the one in D-06 (limited by Drude masking), the one in D-08 (applies near charge neutrality), and the Hall nonlinearity (B-11), which shows more than one carrier but not that none is Dirac-like. The paper's own MBJ calculation gives a CBM of 'ideally linear bands' and 'very small effective mass' (Sec. IV), and my estimate m* of about 0.08-0.14 m_e from Hall density and optical wp agrees with light carriers.

**Literature.** [60] (Rodionov and Syzranov) is a theoretical conductivity study of a Weyl semimetal with donor and acceptor impurities; it is cited for renormalization of the Drude weight [C-006]; it says the temperature dependence of conductivity depends on compensation and impurities, which supports the caveat in the sentence only qualitatively.

**Alternatives.** Dirac-like pockets with E_F above the node, doped by off-stoichiometry, would show these three features too.

**Standard practice.** Spectroscopic evidence of the band dispersion (ARPES, quantum oscillations with Berry phase) would test 'massless-Dirac'; none is offered.

**Strongest reading.** Taken together the three observations give no sign of a dominant Dirac contribution; none rules it out, as the paper itself says in the same sentence.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Sec. IV (linear CBM), Fig. 5(b); C-006
- **Would settle it:** Band dispersion near E_F from ARPES or from quantum oscillations (effective mass, Berry phase).

### D-10: Plasma frequencies on cooling

**Check.** Fig. 5(b): wp from 150 to 180 meV and wp_scr from 29 to 34.5 meV on cooling from 295 to 5 K, monotonic with small error bars. Their ratio gives eps_inf of about 27 at both ends (150.5/28.5 squared and 180/34.5 squared), consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-11: Comparison with GdPtBi values

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D, p. 7)

**Internal evidence.** DyPtSb: wp of 150-180 meV (1210-1450 cm^-1) and wp_scr of 230-278 cm^-1. No temperature is specified for the comparison.

**Literature.** [46] gives the unscreened plasma frequency of GdPtBi as about 300 cm^-1 at 10 K, from a screened edge near 30-40 cm^-1 and eps_inf of 70-100 (Fig. 2b of [46] shows the eps1 zero crossing moving to about 130 cm^-1 at 300 K) [C-001]. At 10 K DyPtSb's wp is therefore about 5 times and wp_scr about 8 times larger; near 300 K the screened values differ by about 2. 'Slightly larger' holds only near room temperature. The statement that the temperature evolution differs is correct: [46] has the edge and Drude weight decreasing toward T = 0.

**Alternatives.** None.

**Standard practice.** State the temperature at which values are compared.

**Strongest reading.** DyPtSb's plasma frequencies exceed GdPtBi's at all temperatures, by a factor of about 1.2 to 2 near 300 K and about 5 to 8 at 10 K; the trends are opposite.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-001
- **Would settle it:** Quote the GdPtBi values at the same temperatures.

### D-12: Low-carrier narrow-gap state

**Claim (verbatim).** "Therefore, DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state" (Sec. III.D, p. 8)

**Internal evidence.** Low carrier density (about 1e18 cm^-3 from Hall, Fig. S3f, and a plasma edge near 250 cm^-1) is supported. 'Narrow-gap' rests on the MBJ non-magnetic calculation (27 meV, E-02), which changes to 0.25 eV with a 1 % lattice change (E-05); the GGA calculation gives zero gap and inversion (E-04); no experimental gap is shown: sigma1 has no absorption edge below 0.25 eV and the SM calls the 2.4 eV band an estimate for 'the energy gap' (D-13). The metallic-like rho below 30 K and the strong Drude response indicate a degenerate semimetal.

**Literature.** [53] reports an optical gap of about 1 eV and optically non-metallic behaviour for TiCoSb-type compounds, and [54] narrow indirect gaps of 0.095-0.23 eV with GGA for LiSnAl and LiSiIn [C-010, C-011]; I read only the abstracts. These are non-magnetic closed-shell compounds without a Drude response, a different regime from DyPtSb. They do not support 'consistent with theoretical optical results' beyond a general similarity.

**Alternatives.** A doped semimetal with an inverted or zero-gap band structure (the GGA result).

**Standard practice.** A gap claim is supported by an activation or optical absorption edge measurement.

**Strongest reading.** DyPtSb is a low-carrier (about 1e18 cm^-3) semimetal-like conductor; the gap, if any, is not measured.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 6, Fig. S7(a), Fig. S6 caption; C-010; C-011
- **Would settle it:** A measured gap (temperature-dependent Hall density or optical absorption edge at low energy) on samples of known stoichiometry.

### D-13: 2.4 eV band called the gap

**Check.** Fig. S6 shows sigma1 peaking near 20000 cm^-1 (2.4 eV). The main text reports a 27 meV gap (Sec. IV) and a Drude response with sigma1 rising only above about 2000 cm^-1 (0.25 eV); a 2.4 eV gap is incompatible with both, and the inset DOS labels 2.5 eV as transitions across the 'gap'. The broad 2.4 eV band is an interband transition between occupied and unoccupied states, not an energy gap.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM Fig. S6 caption vs Sec. IV (27 meV), Fig. 4(b)

### D-14: Single Drude term

**Check.** A single Drude term is a limitation the paper acknowledges. At 5 K the Hall analysis gives mobilities differing by a factor of about 6 (691 to 4571 cm2/Vs), so two Drude terms with different gamma would be expected; the broad Lorentzian L1 can absorb one. No fit uncertainties, residuals or alternative models are shown. It affects wp, gamma, sigma_dc (D-02, D-05) and the 'no linear sigma1' reading (D-06).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) inset; SM Sec. S3 mobilities

## Group D summary

- Verdicts: 6 Supported, 7 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
