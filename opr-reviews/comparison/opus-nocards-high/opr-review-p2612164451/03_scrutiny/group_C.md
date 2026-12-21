# Group C: Magnetoresistance and weak antilocalization

Re-read: Sec. III.B pp. 6-9; Fig. 4 (rendered at 250 dpi), Fig. 5 (220 dpi), Fig. S8; Eq. (2).

### C-01: MR approaching 1200 % at 2 K, 9 T

**Claim (verbatim).** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions." (Abstract)

**Internal evidence.** Fig. 4(a), 11.4 nm film: MR = 1220 % at +/-9 T and 2 K; symmetric in field; symmetrization stated. Other films: 178 % (22.3 nm), 185 % (32.5 nm), 340 % (41.2 nm). One sample per thickness; the 8.3 nm film is not shown.

**Literature.** STA/STO in [28] reached ~40,000 % at 9 T [C-002]; SNO/STO up to 150,000 % [C-009]. 1200 % is large but well within what STO-based stacks show.

**Alternatives.** The observation itself does not need excluding alternatives. What carries the MR is a separate question: [28] attributes such MR to high-mobility STO-side channels with mobilities of 5,000-10,000 cm2/Vs [C-002]; in a classical two-carrier picture, MR of ~12 at 9 T needs mu B of order 3.5, i.e. mu of order 4,000 cm2/Vs. The abstract's phrase "in the ... films" should be read as "in the STA/STO samples".

**Standard practice.** Geometry and contact layout for each data set are not stated (P-9); raw R(B) is not shown (P-10). Optional for an observation.

**Strongest reading.** The STA/STO sample with an 11.4 nm film shows MR of ~1220 % at 2 K and 9 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)

### C-02: "Tenfold" enhancement in the "thinnest" film

**Claim (verbatim).** "Quite remarkably, the thinnest 11.4-nm STA film [Fig. 4(a)] displays an enormous, order-of-magnitude enhancement in MR—reaching up to 1200% at 2 K under a maximum applied field of 9 T. This represents a tenfold increase compared to thicker films." (p. 7)

**Internal evidence.** Ratios at 2 K, 9 T: 1220/178 = 6.9, 1220/185 = 6.6, 1220/340 = 3.6. The MR is not monotonic in thickness (41.2 nm > 22.3 and 32.5 nm). An 8.3 nm film is part of the series (Fig. 3(c)), so 11.4 nm is not the thinnest; its MR is not reported (P-16, P-21).

**Strongest reading.** MR at 11.4 nm is 3.6-6.9 times that of the thicker films shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a-d); Fig. 3(c)
- **Would settle it:** MR of the 8.3 nm film and corrected ratios.

### C-03: MR "consistent with" STA and SNO literature [43]

**Claim (verbatim).** "This pronounced, thickness-dependent positive MR is consistent with values previously reported for high-purity STA and isostructural (4d1 oxide films) SrNbO3 thin films [43]."

**Literature.** [43] reports, for SNO/STO, linear MR "as high as 150 000%" and attributes it to "a mobility-driven LMR" [C-009]; [43] contains no STA data (abstract). STA/STO in [28] reached ~40,000 % [C-002]. So the reported MR is of the same kind but 30-100 times smaller, and [43]'s mobility-driven, classical mechanism is relevant to C-06.

**Strongest reading.** Large positive MR is a known feature of STA/STO and SNO/STO stacks; values here are smaller.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-002
- **Would settle it:** a quantitative comparison at matched mobility.

### C-04: Parabolic, Kohler-like MR above 50 K

**Claim (verbatim).** "At high temperatures (T > 50 K), the magnetoresistance exhibits a classical parabolic dependence on the magnetic field (MR ∝ B2), characteristic of Lorentz-force-driven orbital magnetoresistance as described by Kohler's rule"

**Internal evidence.** Fig. 4 covers 2-50 K only; no MR above 50 K and no Kohler plot (MR vs B/rho0) is shown. The 50 K curves look parabolic.

**Strongest reading.** At 50 K the MR is close to parabolic.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** MR above 50 K and a Kohler plot.

### C-05: Low-field cusp

**Check.** Fig. 4(b-d) show a V-shaped minimum at zero field at 2-10 K that rounds off by 30-50 K; at 11.4 nm (Fig. 4(a)) the 2 K minimum is rounder. The observation is as described (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: The cusp is a weak-antilocalization effect

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract)

**Internal evidence.** The paper's own fit needs a prefactor alpha ~10^6 (p. 8), where HLN's per-channel value is of order one. The data say the same: Fig. 5(a) (22.3 nm) shows Delta sigma = -5e2 S/µm = -5e8 S/m at 2 K and 5 T. Against the zero-field conductivity (rho ~9e-8 Ohm cm, i.e. 1.1e9 S/m) that is a 45 % change, the same as the classical MR of Fig. 4(b) at 5 T. As a sheet conductance it is 11 S, which is 9e5 times the quantum unit e^2/(pi h) = 1.23e-5 S. Treated as a 3D correction, e^2/(2 pi^2 hbar l_phi) with l_phi = 33 nm gives ~370 S/m, 1.3e6 times smaller than observed. The film is 55 unit cells thick and the paper's l_phi (~30-35 nm) exceeds the thickness, i.e. it is a single coherent 2D layer. No reading of the geometry gives 10^5-10^6 independent channels. The fitted "WAL" therefore describes the whole classical magnetoconductance, not a quantum correction. Fig. 5(a) shows Delta sigma from 0 to 5 T, so the "cusp" analysed spans fields far beyond any WAL scale. The fit also contains a free classical D B^2 term.

**Literature.** WAL corrections are measured "with respect to e^2/πh ≃ 1.2 · 10−5 S" and are of order one in those units at LaAlO3/SrTiO3 [C-004]. In STA on insulating LSAT, the WAL coefficient is "of the order of the quantum conductance e^2/πh" and Delta sigma_s is plotted in those units [C-001]. HLN is a theory of the two-dimensional random (diffusive) system [C-010]. Linear MR in SNO/STO is mobility-driven and classical [C-009].

**Alternatives.** Classical multi-carrier or mobility-driven linear MR produces a low-field V shape and a large positive MR in high-mobility mixed-carrier systems [C-009, C-002]. A true WAL contribution of order e^2/(pi h) may be present but would be ~1e-6 of the measured Delta sigma, invisible here. Nothing in the paper separates the two; no angle dependence (perpendicular vs in-plane field) is shown, which would test orbital 2D interference.

**Standard practice.** WAL fits are normally made in units of e^2/(pi h) with alpha of order 0.5-1 per channel, in the diffusive limit, with the classical background removed or shown to be small (P-24, P-25).

**Strongest reading.** The samples show a sharp low-field positive MR cusp (C-05). Its magnitude rules out a weak-antilocalization correction as its cause.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 8 (alpha ~10^6); Fig. 5(a); Fig. 4(b); C-004; C-001
- **Would settle it:** Delta sigma in units of e^2/(pi h) after removing the classical background, fitted with alpha of order one, plus the in-plane-field MR.

### C-07: alpha ~10^6 from "numerous parallel channels"

**Claim (verbatim).** "We estimated α (∼ 10^6) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (p. 8)

**Internal evidence.** No citation or count of channels. A 22.3 nm film has 55 unit-cell layers, and the paper's own l_phi (~33 nm at 2-10 K, Fig. 5(e)) is longer than the thickness, so at most a few independent 2D channels (film, interface, substrate) exist. Recomputed above (C-06): the ratio of measured Delta sigma to the quantum unit is 9e5.

**Literature.** Opened sources report alpha of order one per channel [C-004, C-001]. None reports alpha ~10^6.

**Alternatives.** As in C-06: the large alpha is what fitting a classical magnetoconductance with a quantum-correction formula produces.

**Strongest reading.** The fit needs alpha ~10^6; that number is itself the evidence that the formula is being used outside its domain.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 8; Fig. 5(a,e); C-004; C-001
- **Would settle it:** a citation for alpha ~10^6 in a comparable film, or a refit with alpha fixed at the per-channel value.

### C-08: The fits match the data

**Check.** Fig. 5(a) and Fig. S8 show the fitted curves on the data from 0 to 5 T at all temperatures. With four free parameters (alpha, B_phi, B_SO, D) on smooth monotonic curves, a close fit is expected and is not evidence for the model (P-11, P-22). The statement about fit quality is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: B_SO > B_phi below 50 K, so spin-orbit scattering dominates

**Claim (verbatim).** "Below 50 K, BSO significantly exceeds Bϕ, indicating that spin-orbit scattering dominates the overall relaxation rate in this regime."

**Internal evidence.** Read from Fig. 5(b,c): at 2-30 K, B_SO = 1-10 T vs B_phi = 0.15-0.7 T, so B_SO > B_phi as stated; at 50 K they are comparable (B_phi 1.8-3.8 T, B_SO 1.6-2.7 T). The statement about the fitted numbers holds below ~30 K. Its meaning depends on the fit parameters being WAL parameters, which C-06 rejects. B_SO also jumps by a factor of 8 near 12 K for the 11.4 nm film, which the paper calls "anomalous" and does not explain, a sign of an unstable fit.

**Strongest reading.** In the fit, B_SO > B_phi below ~30 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Fig. 5(b,c)
- **Would settle it:** the C-06 refit.

### C-10: l_phi > thickness confirms exceptional film quality

**Claim (verbatim).** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films."

**Internal evidence.** l_phi is set by inelastic and spin-flip dephasing, not by elastic disorder; the paper's own text says so (p. 8). A phase-coherence length of a few tens of nanometres at 2-10 K is ordinary in disordered metal films: STA on LSAT had L_in larger than t for all films up to 25 nm [C-001]. The l_phi values also depend on the WAL interpretation (C-06).

**Strongest reading.** The fitted l_phi (~30-35 nm) exceeds the 22.3 nm thickness; this says nothing specific about structural quality.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 8; C-001
- **Would settle it:** a structural measure of defect density (TEM, X-ray diffuse scattering).

### C-11: l_phi ∝ T^-1/2 implies electron-electron dephasing

**Claim (verbatim).** "Above 10 K, the phase coherence length (lϕ) exhibits a power-law temperature dependence, lϕ ∝ T−p, with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling indicates that electron-electron (e–e) scattering ... is the dominant dephasing mechanism"

**Internal evidence.** Fig. 5(e): the fitted curves follow T^-0.5 from 10 to 50 K for four thicknesses; below 10 K l_phi falls instead of saturating. Recomputed from Fig. 5(b): B_phi = 0.15 T gives 33 nm, 3.8 T gives 6.6 nm, matching Fig. 5(e). l_phi ∝ T^-1/2 means tau_phi ∝ T^-1, the 2D electron-electron form; the reasoning is standard if the parameters are WAL parameters. They are not established (C-06). No uncertainty on p.

**Strongest reading.** The fitted B_phi scales as T^1 between 10 and 50 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Fig. 5(b,e)
- **Would settle it:** the C-06 refit.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (all of group D, F-03)
- Registry changes made in this phase: none
