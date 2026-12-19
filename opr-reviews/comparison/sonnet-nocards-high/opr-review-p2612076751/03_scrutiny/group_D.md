# Group D: Optical response

### D-01: Plasma edge in the far infrared

**Check.** Fig. 4(a): R falls from about 0.8 at 130 cm^-1 to about 0.4 near 500-600 cm^-1 and stays roughly flat to 8000 cm^-1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Two phonon modes at 130-150 cm^-1

**Check.** Two narrow features at about 130-150 cm^-1 are in Fig. 4(a) and fitted as P1 and P2 (Fig. 4b inset). The GdPtBi paper [C-001, full text] reports two phonons, a sharp one at about 140 cm^-1 and a weak one at about 115 cm^-1, 'in agreement with group analysis, which predicts two infrared-active optical modes for the half-Heusler structure', so the comparison holds. Refs. [45, 47] concern NiSn-type compounds and were not read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Screened plasma frequency 230 to 278 cm^-1

**Check.** Fig. 5(b) gives the screened plasma frequency as about 29 meV at 295 K and 34.5 meV at 5 K; times 8.0655 cm^-1 per meV these are 234 and 278 cm^-1, matching the text. Error bars of about 0.5 meV are shown. The loss-function peak is broad (Fig. 4a inset), so the position is a Lorentz-fit value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: sigma1 low and flat below about 2000 cm^-1

**Check.** Fig. 4(b) inset (5 K): sigma1 is about 0.15e3 Ohm^-1 cm^-1 at 130 cm^-1, falls (the Drude tail, D1) to about 0.1e3 by 400-500 cm^-1, stays near 0.1e3 to 2000 cm^-1 and then rises steeply. The word 'flat' fits above about 400 cm^-1; below it the Drude contribution is visible. The two phonons are in the inset.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: No clear linear-in-frequency sigma1 at low energy

**Claim (verbatim).** "In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; Sec. III.D; Fig. 4(b))

**Internal evidence.** The measured sigma1 above about 400 cm^-1 is flat (D-04), so no linear rise is evident there. The window, though, starts at 130 cm^-1 (16 meV), and the Drude term (omega_p about 1450 cm^-1, gamma about 260 cm^-1 from Fig. 5) and the phonons at 130-150 cm^-1 occupy the lowest part. The GdPtBi benchmark [C-001, full text] sees linear sigma1 between 50 and 800 cm^-1 from data that reach 20 cm^-1, in a sample whose Drude weight is very small. So for DyPtSb the region where such linearity would be cleanest (below about 300 cm^-1) is overlapped by the Drude tail, and no Drude-subtracted interband sigma1 or a calculated sigma1 for DyPtSb is shown. The low-frequency extrapolation used in the Kramers-Kronig step is not stated.

**Literature.** [C-001]: linearity is expected for tilted cones when the chemical potential is at the node, with 2 mu 'below the measurement frequency window'. The same source describes a very low carrier density.

**Alternatives.** If EF lies tens of meV into the bands (n of about 1e18 cm^-3), interband transitions below 2 mu are Pauli-blocked and linear sigma1 would not appear whether or not crossings exist.

**Standard practice.** Claims of presence or absence of power laws come with the fit range and the Drude subtraction, and the window must reach well below 2 mu (P-25).

**Strongest reading.** Above about 400 cm^-1 up to 2000 cm^-1 the measured sigma1 is flat with no linear rise; absence of linearity at lower energy is not tested because of the 130 cm^-1 cut-off and the Drude overlap.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. 5(b); C-001
- **Would settle it:** THz or far-IR data below 100 cm^-1 and the interband sigma1 after Drude subtraction, compared with sigma1 calculated from the DFT bands at the measured n.

### D-06: Absence of power law shows no three-fold crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6)

**Internal evidence.** The inference reverses the cited result. In GdPtBi [C-001] linear sigma1 is found only because the chemical potential sits at the triple points (the paper's DFT puts them 18 meV below EF and notes that 2 mu must be below the window) and the Drude contribution is very small. DyPtSb has a large Drude weight (omega_p about 180 meV), n of order 1e18 cm^-3 and a Fermi energy of order 20 meV for linear bands with v_F of about 1e5 m/s (the GdPtBi calculation in C-001 gives v_F of 0.5-2.8e5 m/s; own estimate EF = hbar v_F k_F with k_F = (3 pi^2 n)^(1/3) = 3.1e8 m^-1, about 20 meV, unverified judgement), which would block transitions below about 2 EF = 40 meV (320 cm^-1). The authors' own GGA bands (Fig. S7a) show a linear crossing at EF, and their MBJ gap is only 27 meV, so band features of the relevant energy exist in the calculations. No sigma1 is calculated for DyPtSb.

**Literature.** [C-001] as above. The authors' own sentence earlier in Sec. III.D hedges that the comparison 'should not be overinterpreted'.

**Alternatives.** Pauli blocking by a displaced chemical potential; a Drude term masking a small linear interband part; a gap or inverted gap as in the MBJ and GGA bands respectively.

**Standard practice.** To infer absent band crossings from sigma1 one compares to sigma1 computed from the band structure at the measured EF.

**Strongest reading.** The absence of a visible linear sigma1 above 400 cm^-1 is compatible with a chemical potential away from any crossing; it does not show crossings are absent.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. S7(a); C-001
- **Would settle it:** sigma1(omega) calculated from the GGA and MBJ bands with EF set from the Hall density, compared with the data.

### D-07: Plasma-frequency trend differs from GdPtBi

**Check.** Ref. [46] (full text, C-001): 'At lower temperatures, this mode narrows and loses its spectral weight in accordance with decreasing nu_pl^scr at T -> 0', i.e. the screened plasma frequency falls on cooling in GdPtBi, whereas it rises on cooling in DyPtSb (Fig. 5b). The statement is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Optics consistent with the transport data

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Sec. III.D; Fig. 5(a))

**Internal evidence.** Eq. 3 recomputed with Fig. 5(b) values reproduces the optical sigma_dc: omega_p = 180 meV and gamma = 260 cm^-1 give 135 S/cm, and omega_p = 150 meV, gamma = 150 cm^-1 give 163 S/cm, matching the plotted 0.133e3 and 0.162e3 Ohm^-1 cm^-1. The comparison to transport (Fig. 5a): optical sigma_dc falls by 21% from 295 K to 35 K (0.162 to 0.128e3), transport by 46% (0.22 to 0.12e3); at 295 K the optical value is 26% below transport; below 35 K transport rises by 25% (to 0.15e3) while the optical value rises by 4%. So the sign of the trend from 295 to 35 K agrees and the magnitudes do not. No uncertainty is attached to either curve; the transport value depends on the geometry of mm-sized cubic crystals (Fig. S1d) and the optical value on a single Drude term fitted from 130 cm^-1 (the paper says three bands contribute at 2 K).

**Literature.** Not needed.

**Alternatives.** Geometry error in rho or a surface layer in reflectivity can each explain 20-30%; a single Drude term for multiband carriers gives an average plasma frequency and scattering rate.

**Standard practice.** Compare optical sigma_dc to transport with stated uncertainties; where they differ by more than the uncertainties, say so.

**Strongest reading.** The optical Drude parameters reproduce the sign of the transport trend from 295 to 35 K and the order of magnitude of sigma_dc (within 26%), not the size of the changes or the low-temperature upturn.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** Uncertainties on both curves, and a multi-component Drude analysis including the low-frequency range.

### D-09: Eq. 3 and ref. [6] account for sigma_dc and rho

**Check.** Eq. 3 is an identity, so ωp and γ give sigma_dc by construction; the real test is D-08. The scattering rate rises on cooling by about 70% (150 to 260 cm^-1, Fig. 5b inset), which is not the usual metallic trend and is not discussed. Ref. [6] (HoPdBi, full text, C-005) reports resistivity with 'two parallel conducting channels of semiconducting and metallic character'; it contains no plasma frequency, reflectivity or optical scattering rate, so 'similar behavior' can only refer to the shape of rho(T).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; Fig. 5(b); C-005
- **Would settle it:** 

### D-10: No Dirac/Weyl scaling of the Drude weight

**Claim (verbatim).** "In contrast, DyPtSb does not exhibit this characteristic Dirac/Weyl-semimetal scaling, since ωp decreases upon warming." (Sec. III.D, p. 8; Fig. 5(b))

**Internal evidence.** The observation is right: omega_p falls from about 180 meV at 5 K to 150 meV at 295 K. But the Dirac/Weyl T^2 scaling is derived for temperatures above the chemical potential. The source for W_D proportional to T^2 [C-002, full text] gives it 'in the large T limit'; the n proportional to T^3 statement [C-003] holds for T above T_F; and [C-004] notes that a Weyl semimetal with a finite chemical potential behaves like an ordinary metal at T much less than |mu|. With EF of order 20 meV (about 240 K, see D-06) the 5-300 K range is mostly at or below the degenerate regime, where omega_p is expected to be nearly constant. So the absence of T^2 scaling does not discriminate. Also, omega_p^2 is proportional to n/m*, and the effective mass is not independently measured.

**Literature.** [C-002], [C-003], [C-004] as above; the paper itself notes in the next sentences that multiband transport and a shifting chemical potential 'may renormalize the apparent Drude weight' [60].

**Alternatives.** Degenerate carriers with a weak temperature dependence of m*; thermal activation across a small gap, which would make omega_p grow with T (not seen).

**Standard practice.** Scaling tests are made where the scaling is predicted to hold, with the chemical potential estimated from Hall density (P-26).

**Strongest reading.** omega_p decreases on warming, so the Drude weight does not follow T^2 in 5-295 K; this is expected for a degenerate carrier density and is not evidence against Dirac bands.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-002; C-003; C-004
- **Would settle it:** An estimate of mu from the Hall density and band velocity, and Drude weight data at temperatures above mu/k_B.

### D-11: Better described as a low-carrier narrow-gap semimetal or semiconductor-like state

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp, and the multiband Hall response argue against a dominant massless-Dirac contribution. Therefore, DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state" (Sec. III.D, p. 8)

**Internal evidence.** Two of the three arguments are weak (D-05, D-10) and the third (multiband Hall) is only partly supported (B-11). The positive description rests on the calculation: the optics show a free-carrier Drude term (n of about 1e18 cm^-3, a degenerate carrier density) and no measured gap. A 27 meV gap (218 cm^-1) would lie inside the window under the Drude term; it is neither seen nor excluded. The GGA bands give zero gap with inversion (Fig. S7a). 'Low-carrier semimetal' is consistent with the transport data; 'narrow-gap semiconductor-like' is a calculation result that depends on the functional (E-03).

**Literature.** [53, 54] predict optical spectra for other compounds (see D-13).

**Alternatives.** A doped semimetal with in-band chemical potential; a gapped state with extrinsic carriers.

**Standard practice.** A gap claim is tested by a measured gap (activation, optical absorption edge or tunnelling).

**Strongest reading.** The data are consistent with a degenerate, low-density multiband conductor with no dominant massless-Dirac carriers; a narrow gap is not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. 5(b); Sec. IV
- **Would settle it:** A measurement sensitive to a gap of a few tens of meV, such as optical data below 100 cm^-1 or an activation analysis of Hall n(T).

### D-12: Optical gap estimate of about 2.5 eV

**Check.** Fig. S6 labels the peak of sigma1 at about 19500 cm^-1 (2.4 eV) 'an estimate for the energy gap' and an arrow in the DOS inset 'Egap about 2.5 eV'. Section IV calculates a 27 meV gap (non-magnetic MBJ) or 15 meV (FM) and Fig. 4(b) shows sigma1 rising already near 2000 cm^-1 (0.25 eV). A maximum of sigma1 at 2.4 eV is an interband peak (Pt and Dy 5d to Sb 5p type, Fig. 8), not a gap. The two statements of the gap differ by two orders of magnitude within the same paper.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6 caption versus Sec. IV; Fig. 4(b)
- **Would settle it:** 

### D-13: Comparable optical responses predicted for related half-Heuslers

**Check.** Only abstracts were obtained. [53] (C-006): MCoSb compounds (M = Ti, Zr, Hf), DFT, 'optically non-metallic behavior ... optical band gap being around 1 eV'. [54] (C-007): LiSnAl and LiSiIn, DFT, gaps 0.095-0.591 eV, 'strong low-energy absorption'. These are intrinsic semiconductors of other chemistry, with no free-carrier Drude term, whereas the DyPtSb spectra have a Drude term and a plasma edge; whether the interband spectra resemble each other cannot be judged from abstracts.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-007
- **Would settle it:** The full text of [53] and [54] with their calculated sigma1 curves.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05, D-10 (used by D-06, D-11)
- Registry changes made in this phase: none

