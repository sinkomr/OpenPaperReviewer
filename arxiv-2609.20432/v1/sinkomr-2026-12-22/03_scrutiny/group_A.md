# Group A: samples and bulk

### A-01: Crystal structure

**Check.** Refinement (R1 = 0.028, 297 observed reflections) and STEM support the PbClF type. Table S1 prints space group "P 42/nmm", which is a typographical slip given the coordinates and the main text (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables S1-S3; Fig. S2
- **Summary:** Refinement and STEM agree; one table label is wrong.

### A-02: Bulk metallic ferromagnet

**Claim (verbatim).** "UAsS crystals are, in the bulk, metallic ferromagnets" (Abstract)

**Internal evidence.** M(H) shows square hysteresis along [001] at 2 K (Fig. 1c, S3c), M/H(T) rises near 120-130 K, Cp has a lambda anomaly, rho(T) a kink, Kerr domains are imaged, and pressure shifts the transition.

**Literature.** Consistent with the older work the paper cites on UAsY compounds (not opened here).

**Alternatives.** A surface or impurity ferromagnet is excluded by the Cp anomaly and the bulk-scale moment.

**Standard practice.** Magnetometry plus specific heat plus transport is the normal demonstration (P-5, P-8).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c-f; Fig. S3
- **Summary:** Several independent bulk probes show ferromagnetism in a metal.

### A-03: TC = 126 K

**Claim (verbatim).** "bulk ferromagnetism sets in below 126 K" (p.6; Fig. 1c)

**Internal evidence.** Fig. 1c states 126 K. Elsewhere: Cp anomaly at about 115-120 K (Supp. C), about 117 K in the pressure samples (Supp. F), about 130 K from Kerr contrast (Supp. D), above 120 K from point contacts. No method or uncertainty is given for 126 K. theta_W is 137 K (S3b).

**Literature.** No outside check needed.

**Alternatives.** Different samples, thermometry and criteria can give a 10-15 K spread; the paper does not say which batch each measurement used.

**Standard practice.** A TC with its criterion and uncertainty (P-3, P-11).

**Strongest reading.** Ferromagnetism sets in between about 115 and 130 K, depending on the probe and sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Supp. Notes C, D, F
- **Would settle it:** State the criterion and measure TC on one batch by all probes.
- **Summary:** TC varies from about 115 to 130 K across the paper with no criterion given.

### A-04: Effective moments consistent with ordered moment

**Claim (verbatim).** "The effective magnetic moments extracted from a Curie-Weiss fit are 2.2 µB per U for H∥[001] and 0.6 µB per U for H⊥[001], consistent with the ordered magnetic moment µord = 1.24 µB" (p.6)

**Internal evidence.** Fig. S3b,e give mu_eff = 2.24 and 0.6 muB from Curie-Weiss fits. An effective (paramagnetic) moment and an ordered moment are different quantities, so their numerical difference is no test of consistency. The paper's own M(H) at 2 K saturates near 0.92 +/- 0.05 muB/F.U. (Fig. 1c), below the 1.24 muB quoted from neutrons; this is not discussed.

**Literature.** Ref. 48 was not opened.

**Alternatives.** Canting, incomplete saturation or sample differences could explain 0.92 against 1.24.

**Standard practice.** Compare the saturation magnetization with the neutron moment and state the fit range (P-11).

**Strongest reading.** The effective moments are as fitted; an ordered moment below them is expected for a U magnet with partly itinerant 5f states, but is not itself a consistency check.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6; Fig. 1c; Fig. S3
- **Would settle it:** Quote M_sat beside the neutron value.
- **Summary:** Compares unlike moments and omits its own smaller saturation moment.

### A-05: DFT moment consistent with experiment

**Claim (verbatim).** "The magnetic groundstate is ferromagnetic, with 2.18µB per U atom, consistent with our experimental fit." (Supp. Note H, p.39)

**Internal evidence.** Supp. H: the LSDA ground state has 2.18 muB per U, "consistent with our experimental fit". The fit meant is the Curie-Weiss effective moment (2.24 muB). DFT gives a ground-state (ordered) moment, whose counterpart is the ordered moment: 0.92 muB from Fig. 1c, or 1.24 muB from ref. 48. The paper does not say whether 2.18 is a spin or a total moment. If total, it exceeds the measured values by a factor of about 1.8-2.4; if spin only, an opposing orbital moment could bring the total close to them.

**Literature.** No outside source needed; the three numbers are in the paper.

**Alternatives.** 2.18 is a spin moment only, which is plausible for uranium in LSDA with spin-orbit coupling; the orbital part is not given, so disagreement is not shown.

**Standard practice.** Report spin, orbital and total moments against the ordered moment; test Hubbard U or DMFT (P-18).

**Strongest reading.** The calculation is ferromagnetic; agreement of its moment with experiment is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note H; Fig. 1c; p.6
- **Would settle it:** Total (spin plus orbital) DFT moment, and band topology recomputed at the measured moment.
- **Summary:** The calculated moment is compared with an effective moment; spin and total moments are not stated, so agreement is not shown.

### A-06: Pressure raises TC

**Check.** Fig. S8 shows the resistivity kink moving up at 5.7 K/GPa to 1.4 GPa on the pressure samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** The kink moves monotonically upward with pressure.

### A-07: Not a pressure-induced superconductor candidate

**Claim (verbatim).** "UAsS is not a candidate for a pressure-induced ferromagnetic superconductor as observed in other ferromagnetic systems – for example, UGe2 99 and UAs2 47" (Supp. Note F, p.37)

**Internal evidence.** The data cover 0-1.4 GPa down to 6 K, where TC rises.

**Literature.** The arXiv version of the UAs2 work (ref. 47) describes UAs2 as an antiferromagnet (about 274 K) that superconducts near 20 GPa [C-006]; it is not a ferromagnetic example, and its pressure is far above 1.4 GPa.

**Alternatives.** Suppression of order could set in at higher pressure.

**Standard practice.** A statement about a candidate needs the pressure range in which superconductivity occurs in the comparison systems (P-9).

**Strongest reading.** Up to 1.4 GPa, pressure strengthens ferromagnetism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; C-006
- **Would settle it:** Measurements to tens of GPa.
- **Summary:** Holds only to 1.4 GPa; UAs2 is an antiferromagnet, not a ferromagnet.

### A-08: No heavy-fermion physics in bulk

**Claim (verbatim).** "A standard Sommerfeld–Debye analysis … yields a small electronic term (γ = 0.022 J K−2 mol−1), consistent with the presence of magnetic order, weak Kondo screening of the magnetic moments and the absence of any heavy-fermion physics in bulk UAsS." (p.7)

**Internal evidence.** Fig. S4 gives gamma = 22(1) mJ/K2 mol from a fit below about 5 K. That excludes a large heavy-fermion mass. It does not measure Kondo screening. Above TC, rho rises on cooling (Fig. 1e: about 420 at 300 K to about 500 muOhm cm near 135 K), which the paper does not discuss. Supp. C itself says Kondo effects "may play a non-negligible role" in Cp at higher temperature.

**Literature.** USbTe, same space group and TC = 125 K, has gamma = 40 mJ/K2 mol, a -ln T resistivity above TC, and is reported as a bulk Kondo-lattice ferromagnet with Kondo-induced flat bands [C-001]. So a moderate gamma and a ferromagnetic state do not exclude bulk Kondo physics in this family.

**Alternatives.** Negative slope could come from critical spin scattering or disorder (the related UAsSe shows an impurity-type Kondo-like term, ref. 50, not opened).

**Standard practice.** Magnetotransport or bulk-sensitive spectroscopy across TC (P-6). gamma of the ordinary-metal reference is absent.

**Strongest reading.** The bulk has a moderately enhanced gamma and no large heavy mass at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; Fig. 1e; C-001
- **Would settle it:** Bulk-sensitive spectroscopy (soft X-ray ARPES, optics) near EF above and below TC.
- **Summary:** gamma = 22 rules out very heavy carriers, not bulk Kondo correlations.

### A-09: No bulk anomaly near 50 K

**Check.** Fig. 1e,f and S3 show smooth bulk curves around 50 K. The Kerr domains change on cooling (S6), which the paper attributes to a possible spin reorientation at an unstated temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f; Fig. S3
- **Summary:** No sharp feature is visible near 50 K in the bulk data.

### A-10: Point-contact Kondo feature

**Claim (verbatim).** "This maximum has a log-behavior, as can be seen from the inset in Fig. S7b, and could be due to the Kondo-scattering at the interface" (Supp. Note E, p.36)

**Internal evidence.** Fig. S7b,c show zero-bias maxima in dV/dI with a logarithmic tail. The note argues that the Cu contact (S7a) is in the thermal regime, where dV/dI follows rho(T), which itself falls on warming above TC.

**Literature.** Ref. 94 not opened.

**Alternatives.** Heating in a thermal-regime contact, or a disordered interface, can give the same maximum; only the Pt and Ag spectra and no regime analysis are offered to exclude it.

**Standard practice.** Establish the contact regime before reading spectroscopy from it (P-6).

**Strongest reading.** Some contacts show a logarithmic zero-bias maximum of unclear origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; Supp. Note E
- **Would settle it:** Contact-size analysis showing a spectroscopic regime.
- **Summary:** The contact regime is not established, so a Kondo origin stays one possibility.

### A-11: U/S is the most favorable termination

**Check.** The sentence points to Supp. Note A, which gives an ELI-D bonding argument naming two candidate planes (U-S/As and S-S) and no cleavage or surface energies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6; Supp. Note A
- **Would settle it:** Slab cleavage energies for both planes.
- **Summary:** No termination energies are computed.

## Group A summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
