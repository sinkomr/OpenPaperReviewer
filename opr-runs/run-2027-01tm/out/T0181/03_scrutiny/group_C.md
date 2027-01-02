# Phase 3: Group C, Helicity-dependent current

### C-01: C vanishes at normal incidence and is odd in angle

**Claim (verbatim).** "We show that the helicity dependent current vanishes at normal incidence and reverses sign with the angle of incidence" (Abstract)

**Internal evidence.** Fig. 3a passes through zero within about 0.03 nA cm^2/W at theta = 0 and is odd in theta. The reviewer's fits to Fig. 2 give C of opposite sign for opposite theta (+0.56 and -0.49 at 50 degrees). The absolute sign differs between figures (C-02), which does not affect this statement.

**Literature.** Same behaviour as McIver et al. [C-005] for a topological insulator.

**Alternatives.** A leftover thermal or contact signal is unlikely to follow waveplate helicity and change sign with theta.

**Standard practice.** Two planes of incidence are shown, which adds support.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 2a,b
- **Summary:** Seen in both the traces and the fitted values.

### C-02: Fitted amplitudes against angle

**Claim (verbatim).** "The amplitudes of these four contributions extracted from the fits are plotted as functions of the incident angle θ" (Sec. III, Fig. 3)

**Internal evidence.** At theta = -50 Fig. 3 gives C = -0.49, L1 = +0.35, L2 = +0.16. At the same theta Fig. 4c gives +0.565, -0.18, -0.28, and the reviewer's fit to the Fig. 2a trace gives +0.56, -0.12, -0.32. Fig. 3 at -50 instead matches the trace labelled +50 (-0.49, +0.32, +0.18). The same pairing holds at 25 degrees. So the sign of theta in Fig. 3 is opposite to that in Figs. 2, 4 and 5a. L1 at one nominal condition also takes three magnitudes: about 0.12 (traces), 0.18 (Fig. 4c), 0.23 (Fig. 5b).

**Literature.** Not a literature question.

**Alternatives.** A sign convention for theta or a mislabelled legend; the L1 spread is not explained by a sign.

**Standard practice.** One value per condition (P-7).

**Strongest reading.** The magnitudes of C agree; odd parity holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a,b, 3a-c, 4c, 5b
- **Would settle it:** The raw scans with a stated sign convention and a table of fit values.
- **Summary:** Fig. 3 has the opposite angle sign to the traces and Fig. 4c, and L1 differs between figures.

### C-03: CPGE and circular photon-drag shift current separated

**Claim (verbatim).** "C exhibits both sin θ and sin(2θ) contributions, providing clear evidence for the coexistence of CPGE and the circular photon drag induced shift current" (Sec. III, p. 5; Abstract sentence 3; Conclusion)

**Internal evidence.** The fitted J_CPGE and J_shift are not printed although the caption says parameters are shown. A reviewer fit of all 21 C(theta) points gives J_CPGE about 0.39, J_shift about 0.24 nA cm^2/W, rms 0.027 (one sine: 0.035). A one-parameter optics curve, t_s t_p sin(theta_internal), gives rms 0.029 for an assumed real index 1.5, but 0.038 for index 5, and 0.034-0.045 with a 1/cos spot factor. The saturation can be optical, depending on unmeasured constants.

**Literature.** Xie and Nagaosa [C-001] predict a photon-drag C proportional to cos(theta) sin(theta), for ideal field projections and without Fresnel factors. Both mechanisms have the same symmetry (odd in theta, sin2a, transverse).

**Alternatives.** Fresnel transmission, absorption and spot elongation changing with theta; a single surface CPGE; nothing in the paper excludes them. The authors' reply, that the two terms have different angle laws, needs those laws to hold without optical factors.

**Standard practice.** Correct the angle dependence for the optical fields inside the film, and use a variable that differs between mechanisms, such as photon energy, front/back illumination or an index-matched geometry (P-6).

**Strongest reading.** C is odd in theta and saturates faster than sin(theta) towards 50 degrees, as a mix of the two mechanisms would allow.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-001
- **Would settle it:** Front- against back-side illumination: a photon-drag term follows the direction of q, a top-surface term does not behave the same way.
- **Summary:** A two-sine fit cannot separate mechanisms of identical symmetry; optical factors can mimic the second term and no parameters are reported.

### C-04: C reflects surface spin states

**Claim (verbatim).** "reflecting the coupling between photons and spin polarized surface states" (Abstract; Sec. III, p. 4)

**Internal evidence.** The evidence is the theta parity and the suppression at phi = 90. Both follow from in-plane isotropy for any source of a helicity current, including bulk photon drag (C-06).

**Literature.** Yang et al. [C-003] find PdTe Fermi arcs on the (010) side surface and state they cannot be observed on (001). The orientation of these films is not reported, and the paper does not show that arcs exist on the illuminated surface. Chapai et al. [C-004] refer to the same (010) result.

**Alternatives.** Bulk circular photon drag; trivial Rashba-split surface or interface states; substrate-interface inversion breaking.

**Standard practice.** A surface-sensitive test: gating, capping, surface modification, or orientation-controlled films (P-4).

**Strongest reading.** A helicity-dependent current consistent with, among others, a surface origin is measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4; C-003
- **Would settle it:** Film orientation from XRD and a comparison of differently terminated or capped surfaces.
- **Summary:** Parity and plane-of-incidence tests do not single out surface states, and the cited Fermi arcs lie on a side surface.

### C-05: Suppression of C in the y-z plane

**Check.** Fig. 4c gives 0.565 against 0.08, a factor of about 7; the reviewer's fits to Fig. 4a give 0.55 against 0.07. One angle only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** A factor of about seven is seen.

### C-06: Suppression fits surface states

**Check.** It is consistent, but it does not discriminate: for an in-plane isotropic film a helicity current along the plane of incidence is forbidden whatever its mechanism [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Consistent, though any isotropic mechanism predicts the same.

### C-07: Expected angle laws

**Claim (verbatim).** "From the symmetry considerations of the material, the CPGE response is expected to follow a sin θ dependence" (Sec. III, p. 5)

**Internal evidence.** No derivation or Fresnel correction is given.

**Literature.** sin(theta) holds for the internal field projection in the simplest surface model; measured oblique-incidence photogalvanic currents carry angle-dependent optical factors, for example the 1/(a cos theta + 1)^2 denominator fitted by Mikheev et al. [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Include the optical fields inside the film.

**Strongest reading.** sin(theta) is the leading small-angle form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-006
- **Would settle it:** A derivation with the film's optical constants.
- **Summary:** Holds at small angle; optical transmission factors change it at the angles used.

### C-08: C grows with thickness

**Claim (verbatim).** "thickness dependent analysis reveals that the helicity dependent photocurrent component C scales with film thickness" (Abstract; Fig. 5c)

**Internal evidence.** Three films: about 0.19, 0.57, 0.90 nA cm^2/W at nominal 15, 30, 45 nm. No error bars, no repeat, no stated theta or power, thicknesses not measured. The joining line is not a fit and no scaling law is given. Device geometry is not reported, so currents from different devices are not shown to be comparable.

**Literature.** Not a literature question.

**Alternatives.** Device-to-device differences in geometry, resistance, grain size or composition.

**Standard practice.** Measured thickness, several devices per thickness, uncertainties (P-8).

**Strongest reading.** In one series of three nominal thicknesses C increased monotonically.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Several devices per thickness with measured thickness, geometry and conductivity.
- **Summary:** Three single points without uncertainties show an increase, not an established scaling.

### C-09: Thickness trend establishes a bulk contribution

**Claim (verbatim).** "establishing a robust bulk contribution enabled by momentum transfer" (Abstract; Conclusion)

**Internal evidence.** No absorption, conductivity or structure is given against thickness. The step from 'increases up to 45 nm' to 'bulk, from momentum transfer' has two gaps: an increase does not locate the source in the bulk, and a bulk source does not identify photon momentum.

**Literature.** None of the sources opened gives this inference.

**Alternatives.** Film absorption increasing with thickness (unmeasured, but tens of nanometres is the usual scale of absorption depth in metals), better crystallinity or continuity in thicker films, changing conductance and photothermal response, changing interface fields. Nothing rules these out.

**Standard practice.** Absorbed-power normalization and a thickness series extending well past the absorption depth.

**Strongest reading.** C depends on film thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Fig. 5c
- **Would settle it:** C per absorbed photon, with measured absorption, over films from a few nm to well beyond the absorption depth.
- **Summary:** Thickness dependence without absorption or transport data does not show a bulk source, still less a photon-momentum one.

### C-10: Not from strain

**Claim (verbatim).** "This behavior indicates that the helicity dependent photocurrent in PdTe is unlikely to originate from strain induced spin splitting of trivial bulk bands" (Sec. III, p. 5; Abstract sentence 6)

**Internal evidence.** Strain is not measured. The argument is that the trend is opposite to one in strained Cd3As2.

**Literature.** The abstract of Liang et al. [C-010] attributes their CPGE to large epitaxial strain from a thickness comparison; it concerns another material and substrate.

**Alternatives.** Strain in PLD PdTe on sapphire may relax differently, and rising absorption with thickness can outweigh a falling strain.

**Standard practice.** Measure strain against thickness by XRD (P-4).

**Strongest reading.** PdTe films do not repeat the thickness trend of the Cd3As2 films.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 5c; C-010
- **Would settle it:** Lattice parameters of the three films and absorption-normalized C.
- **Summary:** No strain measurement; another material's thickness trend cannot exclude strain here.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-09
- Registry changes made in this phase: none
