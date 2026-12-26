# Group F: Electronic structure calculations

### F-01: Narrow-gap semiconductor

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization." (Abstract; Sec. IV, p. 8-10; Fig. 6, Fig. S7)

**Internal evidence.** The abstract says the calculations "revealed" a narrow-gap semiconductor. The result depends on the functional: GGA gives a zero-gap inverted structure with the Fermi level at a Dirac point (Fig. S7a); MBJGGA for the non-magnetic structure gives a 27 meV gap with trivial order (Fig. 6a; F-02, F-03); the FM state with MBJ keeps a partial inversion with a gap of about 15 meV (F-04). The text of Sec. IV and V is more careful than the abstract ("suggests", "the GGA calculations place DyPtSb close to a band-inversion instability"), so the abstract states one of two outcomes as the result. No ARPES, activation gap or other measured band edge decides between them. The optical data show a Drude edge at all temperatures and the transport shows 1e18 cm^-3 carriers, so the real crystal is doped or off-stoichiometric, which the gap statement does not address.

**Literature.** [62] (C-003, full text) compares LDA with MBJLDA for half-Heuslers, reports that the gap or inversion depends on the potential, and lists LuPtSb among compounds with an inverted (negative-gap) structure; [16] (C-004, abstract) reports band inversion strength tied to atomic charge and lattice parameter in 28 compounds. Reported results for Pt-based half-Heusler antimonides therefore differ with functional.

**Alternatives.** A semimetal with inverted or touching bands at E_F, which GGA gives.

**Standard practice.** Use of more than one functional and a comparison with a measured gap or dispersion (P-27).

**Strongest reading.** MBJGGA calculations give a very narrow gap in the non-magnetic phase; GGA gives an inverted zero-gap state and the experiment cannot choose between them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 6, Fig. S7; C-003
- **Would settle it:** ARPES or an activation-gap measurement on the same material.

### F-02: Non-magnetic MBJGGA gap and LuPtSb

**Claim (verbatim).** "suggests that this compound is a semiconductor with a very narrow band-gap of 27 meV. A topologically trivial band order is predicted (the s-type Γ6 states are located above the p-type Γ8 bands), similarly to the recent findings for LuPtSb [16]." (Sec. IV, p. 8; Fig. 6(a))

**Internal evidence.** Fig. 6(a) shows the Gamma6 point about 0.02 eV above the Gamma8 top, which agrees with a gap near 27 meV and with the stated order (Gamma6 above Gamma8, the usual criterion for a trivial half-Heusler). A gap of this size is below the accuracy of a modified Becke-Johnson calculation, which the paper does not discuss.

**Literature.** [16] (C-004) is Al-Sawai et al., PRB 82, 125208 (2010), described in its abstract as a study of 28 half-Heusler compounds including PtSb ones; a 2010 paper is not "recent", and the abstract read does not state a trivial LuPtSb result, so that part is not verified. [62] (C-003, full text) lists LuPtSb among compounds with a negative gap under MBJLDA, which is the opposite outcome (inverted). Which of these a calculation gives for LuPtSb is not settled by what was read.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source that states the compared result and its functional (P-14).

**Strongest reading.** Gap and order in the non-magnetic MBJGGA calculation are as stated; the claimed similarity to LuPtSb is not verified and the 2010 source is not recent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-004; C-003
- **Would settle it:** not applicable

### F-03: GGA inversion and 1% compression

**Check.** Fig. S7(a) shows Gamma6 below Gamma8 with the bands touching near E_F (inverted), and S7(b) shows Gamma6 just above Gamma8 (trivial order) for the 1% compressed cell, as the text says. That a 1% change of lattice parameter flips the order indicates how near the boundary the GGA result is; the experimental lattice parameter and its uncertainty are not compared with that 1%. The figures are in the Supplement, which was available.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7(a), S7(b), Sec. IV

### F-04: Ferromagnetic partial inversion

**Check.** Fig. 6(c) shows Gamma8 and Gamma6 close together near E_F with an inversion along part of the dispersion, consistent with a gap of order 10-20 meV read by eye. The state is a ferromagnet, whereas the compound orders antiferromagnetically below 2.2 K and is only partly polarised at 7 T (A-06), so it is a model of a polarised state, not of the measured one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c), Sec. IV

### F-05: Gap with reduced lattice parameter

**Check.** Reading Fig. 6(d) by eye, Gamma6 lies near +0.10 eV and the top of Gamma8 a few hundredths of an eV below E_F, so the gap looks like 0.13-0.19 eV rather than 0.11 eV; my reading has an uncertainty of a few hundredths of an eV, so this is a possible mismatch, not a firm one. Note also that the Fig. 6 caption calls (b, d) "reduced by 1% cubic lattice parameter", which the text calls pressure.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6(d)

### F-06: Magnetization-direction dependence of bands

**Claim (verbatim).** "different directions of magnetization lead to a pronounced evolution of the valence-band maximum as well as shifts in the position of EF" (Sec. IV, p. 9-10; Fig. 7; Abstract)

**Internal evidence.** Fig. 7 compares bands for magnetisation along [001], [011] and [111] and shows visible differences of the valence-band maximum and of E_F. With spin-orbit coupling a direction-dependent band structure is expected for any ordered magnet, so the result follows from the calculation. Its size depends on the functional and on the treatment of the Dy 4f states (MBJGGA+U with an U_eff whose value is not given in the main text; P-27), and the calculation is for a ferromagnet with the magnetisation set by hand, not for the measured AFM or partly polarised state. The claim is about the calculation, which is what is shown.

**Literature.** Direction-dependent band structure with SOC in magnets is standard.

**Alternatives.** The differences may be sensitive to the 4f treatment and the U value.

**Standard practice.** State U_eff and test its influence (P-27).

**Strongest reading.** In the FM calculation the bands near E_F change with the magnetisation direction; the size depends on the functional and on U.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Sec. IV

### F-07: Band anisotropy accounts for transport anisotropy

**Claim (verbatim).** "reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV, p. 10)

**Internal evidence.** The measured quantity is the angle dependence of rho_xx at 2-4 K, with a two-fold and a four-fold part (D-03). The calculation is a static ferromagnetic one with the field direction replaced by a magnetisation direction; no Boltzmann or Kubo transport, no Fermi-surface cross-section and no angular conductivity is calculated, and the authors state that the Fermi-surface evolution "is beyond the scope of the present work". The measured state at 2 K, 1-9 T, is not a ferromagnet: M at 7 T is about 5.7 mu_B and still rising (A-06). The four-fold amplitude C4 changes sign near 3.8 T while C2 does not (D-04), a sequence the calculation does not address. "Can account for" is weaker than "does", but with no calculation of the observable the link is a suggestion.

**Literature.** Angular MR in cubic magnets can also arise from orbital MR with a slightly tilted field, current-path anisotropy from contact geometry, and anisotropic 4f scattering.

**Alternatives.** Orbital MR from the Lorentz force with a small misalignment, current-path anisotropy from contact geometry, anisotropic magnetic scattering from 4f moments.

**Standard practice.** Calculate the angle-dependent conductivity from the computed bands or at least the Fermi-surface cross-sections (P-27).

**Strongest reading.** Direction-dependent bands exist in the model; that they produce the measured C2 and C4 amplitudes and the sign change is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, Fig. S4, Sec. IV
- **Would settle it:** Angle-dependent conductivity computed from the same bands, or the Fermi-surface cross-sections.

### F-08: DOS and optics

**Claim (verbatim).** "The overall DOS obtained from the calculations is consistent with the optical conductivity measurements." (Sec. IV, p. 10; Fig. 8)

**Internal evidence.** Fig. 8 is the DOS of the FM phase (MBJGGA+U); the optical data are at 5 K, in the paramagnetic phase (T_N = 2.2 K), so the compared states differ. The DOS is a ground-state quantity; optical conductivity needs matrix elements and the joint DOS, and no calculated sigma_1 is overlaid on the data. Qualitatively, a small DOS at E_F and a threshold at a few tenths of an eV agree with the measured rise of sigma_1 from about 0.25 eV (Fig. 4b). A GGA zero-gap inverted structure also has a low DOS near E_F, so the comparison does not choose between the two pictures of F-01. The text bases the agreement on "the absence of a broad linear frequency dependence" (E-08, E-09).

**Literature.** None needed.

**Alternatives.** The same threshold would be obtained from an interband edge in either the gapped or the touching-band picture.

**Standard practice.** Compute sigma_1 directly and compare (P-14).

**Strongest reading.** The DOS and the data are not in conflict; consistency is qualitative and non-discriminating, and the states compared differ.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 8
- **Would settle it:** not applicable

### F-09: Calculations as consistent framework

**Claim (verbatim).** "Overall, the calculations provide a consistent framework for understanding the transport anisotropy and the field-dependent evolution observed experimentally" (Sec. IV, p. 10)

**Internal evidence.** Two links are claimed. (i) Calculation to transport anisotropy: no transport quantity is calculated (F-07). (ii) Calculation to field-dependent evolution: the calculations are of static FM and NM states and, in the authors' words, "do not explicitly follow the evolution of the Fermi surface with magnetic field" (Sec. V); the paper elsewhere calls the anisotropy of the bands "a possible explanation" for the field evolution. A framework that does not predict an observable is a list of compatible statements; "consistent" holds in the sense of not contradicting the data, which is a weak test.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A framework links calculation and experiment through a predicted observable (P-5).

**Strongest reading.** The calculated direction dependence of the bands is compatible with there being an angular dependence of transport; no prediction is compared with the measurement.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** paper: Sec. IV-V, Fig. 3, Fig. 7
- **Would settle it:** A calculation that predicts a measured quantity from the computed bands.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
