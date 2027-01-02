# Group B: The flat band of the Td surface

### B-01: peak width and position

**Claim (verbatim).** "a prominent, sharp peak with a full width at half maximum (FWHM) of ∼ 10 meV near the Fermi level. This intense resonance, centered around −8 meV" (III.B)

**Internal evidence.** Reading the peak maxima from 600 dpi crops (about ±2 mV): -11 mV (Fig. 2a), -5 mV (Fig. 3d), -5 mV (Fig. 4a). The width above the left-hand minimum is about 12 mV in Fig. 2a. No STS temperature, modulation or set point is given, so the width cannot be compared with a resolution limit, and no uncertainty or area-to-area spread is stated.

**Literature.** Wang et al. see the peak near -8 meV at about 300 mK and report area-to-area shifts within a 10 meV scale [C-001].

**Alternatives.** Spatial variation or tip-to-tip differences explain the spread; the paper does not say which.

**Standard practice.** State temperature, modulation and spread (P-2, P-3).

**Strongest reading.** A narrow peak, roughly 10 meV wide, lies between about -11 and -4 meV depending on the data set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3d, 4a; C-001
- **Would settle it:** peak positions and widths over areas and tips, with temperature and modulation stated.
- **Summary:** The narrow peak is shown; "-8 meV" is one value within an unstated spread.

### B-02: prior van Hove attribution

**Check.** Wang et al. attribute this near-EF peak to a van Hove singularity of a surface Fermi-arc state [C-001]. Correctly reported. The paper does not say how its "flat band" relates to that saddle point (see B-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work says this.

### B-03: broader feature near -50 meV

**Check.** Fig. 2a shows a broad maximum near -50 mV; Fig. 4a shows it near -40 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the spectra.

### B-04: consistency with Ekahana et al.

**Claim (verbatim).** "consistent with the more dispersing surface state reported by Ekahana et al." (III.B)

**Internal evidence.** The paper's own Fig. 2b description calls the -8 and -50 meV bands both weakly dispersing along Γ-Y, which sits uneasily with "more dispersing" unless a different direction is meant.

**Literature.** Only the abstract of ref. 50 was read [C-002]: it reports surface Fermi arcs on two terminations and a Lifshitz transition, and says nothing about a state at -50 meV. The publisher page and a repository copy could not be read in this run.

**Alternatives.** Not assessable.

**Standard practice.** Give the momentum and direction of the compared state (P-9).

**Strongest reading.** Cannot be set from what was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** the full text of ref. 50, with the compared band identified.
- **Summary:** The source's full text was not reached.

### B-05: persistence to 40 K

**Claim (verbatim).** "Temperature-dependent STS measurements (Fig. S1), further show persistence of the near-Fermi peak up to 40 K" (III.B)

**Internal evidence.** Only in Fig. S1, which was not supplied (no ancillary files).

**Literature.** Nothing opened reports this temperature series.

**Alternatives.** Not assessable.

**Standard practice.** Spectra with widths versus temperature.

**Strongest reading.** None without the figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.B
- **Would settle it:** Fig. S1.
- **Summary:** The evidence is in missing supplementary material.

### B-06: Kondo effect ruled out

**Claim (verbatim).** "ruling out low-temperature correlated phases as may arise from the Kondo effect." (III.B)

**Internal evidence.** The argument is persistence to 40 K alone.

**Literature.** A Kondo resonance broadens with temperature but does not vanish at T_K [C-008]. In the Fermi-liquid form quoted in [C-009], half width = sqrt((pi kT)^2 + 2 (k T_K)^2). A 10 meV full width at low T gives k T_K = 5 meV / sqrt(2) = 3.5 meV, T_K about 41 K. At 40 K (kT = 3.4 meV) the full width would be 2 sqrt((pi x 3.4)^2 + 2 x 3.5^2) = about 24 meV, before thermal tip broadening (about 12 meV more scale, 3.5 kT). A broadened peak would therefore still be seen. The formula is an approximation used outside its strict range, so the numbers are indicative.

**Alternatives.** A Kondo origin is a priori unlikely with no magnetic impurities and a uniform peak, and the ARPES band points to a band state; these, not the 40 K persistence, argue against it.

**Standard practice.** Fit width against temperature (P-14).

**Strongest reading.** A Kondo origin is implausible on other grounds; persistence alone does not exclude it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** C-008; C-009
- **Would settle it:** width versus temperature compared with thermal and Kondo broadening.
- **Summary:** Persistence to 40 K does not discriminate for a 10 meV resonance.

### B-07: two weakly dispersing ARPES bands

**Claim (verbatim).** "reveals two bands located at binding energies of −8 and −50 meV. These two bands show little dispersion in this direction" (III.B)

**Internal evidence.** Fig. 2b shows two narrow streaks with no visible dispersion over ky = ±0.25 1/Å, which spans the Brillouin zone along b (π/12.6 Å = 0.249 1/Å). The EDC maxima read about -13 and -55 meV (resolution 4 meV); the position difference is treated under B-09.

**Literature.** Consistent with the STS peak seen by others [C-001].

**Alternatives.** A momentum-integrated background or Fermi cutoff cannot make the deeper band; the upper one sits close to the cutoff but is a distinct peak.

**Standard practice.** A fitted dispersion with a bandwidth bound would quantify "little" (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The intensity map shows two nearly flat features along Γ-Y.

### B-08: dispersion along Γ-X and quasi-1D character

**Claim (verbatim).** "but do disperse along Γ–X, characteristic of quasi-1D electronic structure." (III.B)

**Internal evidence.** No figure, panel or calculation in the paper shows any Γ-X dispersion: Fig. 2b is Γ-Y only and Fig. 4d, h are along ky. Nothing supplementary is cited for it.

**Literature.** Wang et al. show surface-state contours and interference patterns elongated along one axis [C-001], which indicates anisotropy, but their data also show strong dispersion of a surface state perpendicular to the chains above EF. No opened source shows these two bands dispersing along Γ-X.

**Alternatives.** A band flat in both directions (localized or (kx, ky)-flat) would look identical in Fig. 2b.

**Standard practice.** Cuts along both axes or a constant-energy map (P-15).

**Strongest reading.** The two features are weakly dispersing along Γ-Y in a crystal with chain anisotropy. "Quasi-1D" for these bands is not demonstrated here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: III.B, Figs. 2b, 4d, 4h
- **Would settle it:** an ARPES cut or map along Γ-X for the two bands.
- **Summary:** The Γ-X dispersion that defines quasi-1D is stated but never shown.

### B-09: ARPES and STS agreement

**Claim (verbatim).** "The corresponding energy distribution curve (EDC) displays distinct peaks at these energies, in excellent agreement with the tunneling resonances observed in the STS spectrum" (III.B)

**Internal evidence.** Read maxima: ARPES -13 and -55 meV; Fig. 2a STS -11 and about -50 mV; Figs. 3d, 4a -5 mV and -40 to -45 mV. Both techniques show a two-peak structure; offsets up to about 8 meV exist, comparable to the peak width.

**Literature.** Not needed.

**Alternatives.** Different temperature, resolution, momentum integration window (ARPES is integrated over a cut) and area.

**Standard practice.** Quote both positions with uncertainties (P-2).

**Strongest reading.** The two techniques agree to within roughly 10 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b, 3d, 4a
- **Would settle it:** fitted peak positions with uncertainties from both.
- **Summary:** Qualitative match; "excellent" overstates an offset of up to 8 meV.

### B-10: no bulk DOS peak

**Check.** Fig. 2c is smooth near EF without a narrow peak. The broadening and k mesh used for it are not stated, which could hide structure narrower than tens of meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted bulk DOS has no distinct peak.

### B-11: surface origin

**Claim (verbatim).** "The absence of these features in the bulk DOS suggests they are inherently surface-derived bands." (III.B)

**Internal evidence.** A k-integrated bulk DOS without a peak is weak evidence by itself; the paper's slab bands (Fig. 4d) add a highlighted state near EF, without a stated layer projection.

**Literature.** Wang et al. attribute the near-EF peak to a surface state by STM and surface spectral-function calculations [C-001]; ref. 50 reports surface arcs (abstract) [C-002].

**Alternatives.** A bulk state with weak kz dispersion would also appear in ARPES at one photon energy; no photon-energy dependence is shown (P-15).

**Standard practice.** Photon-energy dependence or projected bulk bands.

**Strongest reading.** With the cited literature, surface origin of the near-EF peak is well founded; the claim is worded as a suggestion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Weak internal test, but independent opened work supports a surface origin for the main peak.

### B-12: quasi-1D flat band "confirmed by ARPES, DFT, and QPI"

**Claim (verbatim).** "This feature arises from a quasi1D surface-derived flat band as confirmed by ARPES, DFT, and QPI." (IV)

**Internal evidence.** ARPES: flat along Γ-Y (B-07). DFT: the highlighted Td band is flat for ky above about 0.12 1/Å and spans about 35 meV overall (Fig. 4d), along ky only. QPI: a horizontal streak across all qy (E-01), which is also what any narrow local DOS peak produces in a transform, whether or not it is a band. None of the three addresses the chain direction.

**Literature.** Wang et al. describe the same peak as a saddle point (van Hove) and resolve dispersing interference branches up to 300 meV along the cross-chain direction [C-001]. Near EF their picture and a locally flat dispersion can coexist; the paper does not discuss it.

**Alternatives.** A van Hove point with a limited flat region; a localized resonance.

**Standard practice.** Both momentum directions; statement of the flat momentum range (P-7).

**Strongest reading.** A surface-related state, nearly flat along Γ-Y near EF, plausibly produces the resonance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Figs. 2b, 4d; C-001
- **Would settle it:** two-axis ARPES or two-axis QPI with the calculation overlaid.
- **Summary:** Flatness along Γ-Y is supported; "quasi-1D" and confirmation by QPI are not.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
