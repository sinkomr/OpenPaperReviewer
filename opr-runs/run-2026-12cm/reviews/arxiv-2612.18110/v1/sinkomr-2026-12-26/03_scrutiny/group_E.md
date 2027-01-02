# Phase 3: Group E, Inelastic neutron scattering

### E-01: Broad signal at 3.5 K, weak at 35 K

**Check.** Fig. 7c: 3.5 K exceeds 35 K across the whole window, including both ends (about 3.6 units at 0.85 meV and 1.8 at 2.2 meV), so the signal does not end at these energies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Sec. II
- **Would settle it:** Show cuts over the full accessible range, including E < 0.
- **Summary:** The temperature contrast is clear; 0.8 and 2.3 meV are the analysis window, not edges of the signal.

### E-02: Linear-background fit

**Check.** Fig. 7c; the paper states that magnetic signal left at 35 K may bias this fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7c, Table II
- **Summary:** The fit follows the data and its bias is stated.

### E-03: Gain-side difference is negative

**Check.** Figs. 7a,b show maps with a saturated elastic region; no difference cut for E < 0 is plotted, although it enters Eq. (1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 7
- **Would settle it:** Plot D(E) for both signs of E.
- **Summary:** The difference on the gain side is not plotted.

### E-04: Detailed-balance reconstruction

**Check.** With D(E) = S1(E) − S2(E) and S(−E) = exp(−E/kT) S(E), D(E) − exp(E/kT2) D(−E) = S1(E)[1 − exp(−E/kT1 + E/kT2)], so Eq. (1) is right. It removes only a temperature-independent background; phonons are assumed negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 7d
- **Summary:** Eq. (1) is correct under its stated assumptions; the width assumes no residual background (E-08).

### E-05: Polarization shows magnetic origin

**Claim (verbatim).** "The polarized data establish the magnetic origin of the signal: the inelastic intensity is considerably stronger in the SF than in the NSF channel" (Sec. III, p. 7)

**Internal evidence.** Figs. 7e,f: stronger SF intensity; no numerical ratio is given.

**Literature.** Schweika: with P along Q, magnetic scattering is spin-flip [C-012].

**Alternatives.** Spin-incoherent scattering is also mostly spin-flip; it is small for these elements and would not vanish at 35 K.

**Standard practice.** Cuts of SF and NSF on one axis would be good to have.

**Strongest reading.** A magnetic contribution is present.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7e,f; C-012
- **Summary:** SF exceeds NSF in Figs. 7e,f, and temperature dependence agrees.

### E-06: Estimator of the total magnetic cross section

**Claim (verbatim).** "we use σmag = (SFx + SFy + SFz )/2 − NSFx as an approximate estimation of the total magnetic scattering." (Sec. III, p. 7)

**Internal evidence.** With x along Q: SFx = M + (2/3)I_si + B, SFy = SFz = M/2 + (2/3)I_si + B, NSFx = N + I_si/3 + B'. The estimator gives M + (2/3)I_si − N + 1.5B − B'. The weights sum to +1/2, so for B = B' half the background survives. The standard combination 2SFx − SFy − SFz = M, free of B and I_si, and uses data already taken. (SF superscripts are the paper's channels.)

**Literature.** Schweika Eq. 8 gives the standard XYZ separation from spin-flip channels only [C-012].

**Alternatives.** The paper says the estimator vanishes on the energy-gain side. That does not bound B on the loss side: in Fig. 7f the NSF level is about 1 unit at negative energies and 5 to 10 units between 0.8 and 2.3 meV. Reading the Fig. 7e colour map, (SFy+SFz−SFx)/2 = σest + NSFx − SFx, the retained background, comes to about 3 to 6 units of a σest of 6 to 11.

**Standard practice.** P-17.

**Strongest reading.** σest contains the magnetic signal plus whatever half-background remains; it is an upper-biased estimate, and the bias grows with energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 7; C-012
- **Would settle it:** Refit with 2SFx − SFy − SFz, or show the gain side of σest.
- **Summary:** The combination keeps half of any polarization-independent background; the paper's own panels suggest this is a large part of the estimate.

### E-07: Broad magnetic feature near 1.2 meV

**Claim (verbatim).** "INS further reveals a broad magnetic feature centered near 1.2 meV" (Abstract, p. 1)

**Internal evidence.** Table II and Figs. 7c,d,g,h. I digitised Fig. 7g and refitted a resolution-broadened Gaussian: centre 1.16 meV with no background and 1.20 meV with a flat background up to 5 units.

**Literature.** Ma et al. see broad low-energy intensity up to about 2.5 meV, and quote a level near 1.5 meV [C-001].

A background-free combination rebuilt from Figs. 7e to 7g (E-08) gives 1.0 to 1.1 meV.

**Alternatives.** Low-energy side is cut at 0.8 meV by the elastic line.

**Standard practice.** One Q-integrated cut; adequate for the centre.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7, Table II; C-001
- **Summary:** Analyses give centres of 1.0 to 1.25 meV; the temperature and polarization contrast is clear.

### E-08: Intrinsic width about 2 meV

**Claim (verbatim).** "with a fitted intrinsic Gaussian FWHM of about 2 meV." (Abstract, p. 1)

**Internal evidence.** The fit window (0.8 to 2.3 meV, 1.5 meV) is narrower than the quoted FWHM, so neither half-maximum is well sampled. Three fits have no background term; the fourth, with a linear background, gives 1.4(1). Of the three, the detailed-balance spectrum (Fig. 7d, 2.1(3)) removes temperature-independent background by construction and is the authors' best support; the two polarized ones rely on the estimator of E-06. I also read the x-SF and x-NSF colour maps (Figs. 7e,f, same Q box) and formed SFx − NSFx, and 3SFx − 2(σest + NSFx) = 2SFx − SFy − SFz: Gaussian fits give FWHM about 1.1 and 1.2 meV, centres 1.1 and 1.0 meV. Colour-map readings are coarse, so these are indicative. My refit of the digitised Fig. 7g with a fixed flat background of 0, 2, 4 and 5 units (peak about 9.5) gives FWHM 2.1, 1.7, 1.2 and 0.9 meV, chi-squared 20, 19, 18 and 16 for 14 points; the data do not choose. The bg = 0 result reproduces the paper's 2.0(3).

**Literature.** None beyond the paper's data.

**Alternatives.** Residual background (E-06), elastic-tail contribution, asymmetric or damped-oscillator line shape.

**Standard practice.** P-7: vary window, background and line shape.

**Strongest reading.** A broad feature, FWHM between about 1 and 2 meV. 'About 2 meV' rests on the detailed-balance spectrum; the other background treatments give 1.1 to 1.4 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c,d,e,f,g,h, Table II
- **Would settle it:** The 2SFx − SFy − SFz cut from the raw data, empty-can data, and fits with a free background and damped-oscillator line shape.
- **Summary:** Width depends on background treatment: detailed balance gives 2.1 meV, a linear background 1.4, and a background-free reading of the polarized panels about 1.1.

### E-09: Feature is a low-energy CEF excitation

**Claim (verbatim).** "which we interpret as a low-energy CEF excitation of Pr3+" (Abstract, p. 1)

**Internal evidence.** The evidence is a Q-integrated (0.6 to 1.8 Å^-1) broad peak that loses intensity on warming. Both a split doublet and correlated spin excitations do that. The Q dependence in the measured maps is not analysed.

**Literature.** Ma et al. report a continuum with non-monotonic Q dependence at 55 mK, which they argue differs from CEF excitations [C-001]; Bu et al. concluded the 1.5 meV signal in PrZnAl11O19 is not a CEF excitation [C-004]; Kumar et al. take the 1.5 meV feature as the singlet splitting [C-003].

**Alternatives.** Spinon-like or exchange-dispersed excitations; a mixture.

**Standard practice.** P-20: I(Q) against the Pr3+ form factor; single-crystal dispersion.

**Strongest reading.** The feature is compatible with a local CEF transition. The assignment is not discriminated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-001, C-004
- **Would settle it:** Show I(Q) of the 1.2 meV signal against |f(Q)|^2.
- **Summary:** Compatible with a CEF transition, but no Q dependence is shown to separate it from collective magnetic scattering.

### E-10: Origin of the width not determined

**Check.** Follows from a single broad Q-integrated peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** An appropriately limited statement.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-08, E-09
- Registry changes made in this phase: none
