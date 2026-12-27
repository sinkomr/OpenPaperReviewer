# Group F: Strain-profile model and mechanism of the polarity reversal

Re-read for this group: pp. 10–11, Eqs. (3)–(5), Fig. 1(f), Fig. 3(d), Fig. 4(b).

Calculations used below (scratch script in the work folder, not committed). c(t) read from Fig. 1(f): 6.057, 6.161, 6.206, 6.186, 6.132 Å at 3, 6, 10, 20, 40 nm (±0.005 Å). With ts = 1.61 nm and tr = 41.4 nm fixed at the paper's values, Eq. (4) is linear in c0 and c∞; least squares gives c0 ≈ 0.66 Å, c∞ ≈ 5.72 Å, residuals ≤ 0.015 Å. A grid over (ts, tr) counted as acceptable every pair whose residual sum of squares is within 5 × (0.005 Å)² of the best fit, i.e. one reading uncertainty per point. Eq. (3) then gives the profile c(z) − c∞ = c0(1 − e^(−z/ts)) e^(−z/tr), with c(0) = c∞, a maximum at z* = ts ln((tr + ts)/ts) ≈ 5.3 nm, and the following, z measured from the substrate:

| t (nm) | ∂c/∂z at z = t (Å/nm) | c(t) − c(0) (Å) | mean excess c, top half minus bottom half (Å) |
|---|---|---|---|
| 3 | +0.046 | +0.52 | +0.24 |
| 6 | −0.005 | +0.55 | +0.20 |
| 10 | −0.012 | +0.51 | +0.12 |
| 20 | −0.010 | +0.41 | −0.02 |
| 40 | −0.006 | +0.25 | −0.15 |

### F-01: The reversal is not a sign change of the SHC

**Claim (verbatim).** "we demonstrate that the reversal of SOT polarity does not originate from a sign change of the SHC" (Abstract; p. 10)

**Internal evidence.** The argument: the effective SOT changes sign between 3 and 6 nm (B-03), while the computed SHC is positive for every c spanned by the films (E-08). This holds for the quantity computed, the intrinsic SHC of an idealized Mn1.5Co1.5Ga cell at a = 5.77 Å, at the nominal EF, for one unstated tensor component. It does not cover (i) the component and magnetization direction relevant to the torque, (ii) Fermi-level shifts from composition (1.6 vs 1.5 Mn), disorder or interfaces, at a c range where band features sit at EF (E-10), (iii) extrinsic spin Hall contributions, which can have either sign and depend on disorder, which the paper itself says is strongest at 3 nm (D-06).

**Literature.** "Fermi level positioning is critical to the total value of SHC" [C-006].

**Alternatives.** A sign change of the effective spin-Hall source in the 3-nm film, from extrinsic scattering or an EF shift, would explain the reversal without any change of symmetry; nothing in the paper excludes it.

**Standard practice.** SHC(E) for the relevant component; a disorder estimate (P-30).

**Strongest reading.** The computed intrinsic bulk SHC of the model cell keeps its sign over the measured c range, so a sign change of that quantity with c does not explain the reversal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), pp. 8–10; C-006
- **Would settle it:** The SOT-relevant SHC component against energy for each c, together with an estimate of extrinsic contributions for the 3-nm film.
- **Summary:** Only the intrinsic SHC of an idealized cell is shown not to change sign; extrinsic and Fermi-level effects are not excluded.

### F-02: Phenomenological profile and its fit

**Claim (verbatim).** "We describe this behavior using a phenomenological lattice distortion profile … the fitting yields ts≈1.61 nm and tr≈41.4 nm, indicating that lattice distortion is established within the first few nanometers of growth, whereas strain relaxation becomes dominant at much larger thicknesses." (p. 11)

**Internal evidence.** The fit is reproducible from Fig. 1(f) (see the calculation above). But Eq. (4) has four free parameters and five data points; ts lies below the thinnest film measured (3 nm) and tr close to the thickest (40 nm). Over the acceptable region with a physical c∞ (≥ 5 Å), ts ranges from about 0.5 to 2.6 nm and tr from about 30 to 150 nm; the valley of acceptable fits continues to smaller ts and larger tr (e.g. ts ≈ 0.15 nm, tr ≈ 550 nm), but only with c∞ < 5 Å, an unphysical relaxed lattice constant (Phase 7 check). No uncertainties are given (P-3, P-4). The profile is assumed, not measured: no depth-resolved structural data are shown. Eq. (3) also fixes c(0) = c∞ ≈ 5.72 Å, so the layer at the substrate is undistorted (smaller than the cubic 5.77 Å), while the strain picture of p. 4 (A-05), coherent compression by the substrate, puts the largest distortion at the substrate.

**Literature.** In Mn–Co–Ga films the distortion is largest in the thinnest film and relaxes with thickness [C-003].

**Alternatives.** Any curve with one maximum fits five points; the data do not select this form.

**Standard practice.** Depth-resolved strain (TEM geometric phase analysis, or X-ray methods sensitive to strain gradients) before building a mechanism on a profile.

**Strongest reading.** Eq. (4) can be fitted to the five average c values; the parameters are weakly constrained and the profile shape is an assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (4), Fig. 1(f), p. 11; C-003
- **Would settle it:** A measured depth profile of c (or c/a) in at least one 10–20-nm film.
- **Summary:** The fit reproduces five points with four parameters, but ts and tr are weakly constrained and the profile is assumed.

### F-03: Gradient positive at 3 nm, negative for thicker films

**Claim (verbatim).** "The calculated gradient is positive for the 3 nm film but becomes negative for thicker films" (p. 11)

**Internal evidence.** Eq. (5) is a function of z; the paper does not say where it is evaluated. At the top surface (z = t), with the paper's parameters, the statement holds (table above). But at 6 nm the gradient is about ten times smaller than at 3 nm and close to zero, while χDL(6 nm) ≈ χDL(10 nm) (C-03). Over the acceptable (ts, tr) region (c∞ ≥ 5 Å) the 6-nm sign is positive for about 10% of the pairs (435 of 4365) and the 3-nm sign negative for about 0.5% (24 of 4365), so the stated pattern is not robust at 6 nm (P-11).

**Literature.** Not applicable.

**Alternatives.** Not applicable to the calculation.

**Standard practice.** State where the gradient is evaluated and propagate the fit uncertainty (P-4).

**Strongest reading.** At z = t, ∂c/∂z changes sign near t ≈ 5.3 nm for the paper's parameters, i.e. between the 3- and 6-nm films, but only barely for 6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5), p. 11; Fig. 1(f); Fig. 3(d)
- **Would settle it:** The gradient, with its uncertainty from the fit, stated at a defined depth for each thickness.
- **Summary:** True at the top surface for the paper's parameters, but the 6-nm value is near zero and its sign depends on the poorly fixed fit parameters.

### F-04: Reversal of the structural asymmetry

**Claim (verbatim).** "indicating a reversal of the structural asymmetry across the film thickness. A positive gradient corresponds to stronger lattice distortion near the film surface, whereas a negative gradient indicates that the larger lattice distortion shifts toward the substrate interface." (p. 11)

**Internal evidence.** The paper's own Eq. (3) contradicts this. Since c(0) = c∞ and c(t) − c(0) = c0(1 − e^(−t/ts)) e^(−t/tr) > 0, the film surface is more distorted than the substrate interface at every thickness (+0.52, +0.55, +0.51, +0.41, +0.25 Å for 3–40 nm). Averaged over each half of the film, the top half is more distorted for 3, 6 and 10 nm (+0.24, +0.20, +0.12 Å), and the bottom half only from about 20 nm on; this ordering held for every acceptable (ts, tr) pair. The distortion maximum, at ≈ 5.3 nm from the substrate, lies in the top half of the 6- and 10-nm films. A negative gradient at z = t means only that the film extends past the maximum, not that the larger distortion is near the substrate. So in the model, the 6- and 10-nm films have the same sign of structural asymmetry as the 3-nm film, yet the opposite SOT sign.

**Literature.** Not applicable.

**Alternatives.** If a quantity other than the surface gradient or the half-film averages governs the torque, it is not identified in the paper.

**Standard practice.** Define the asymmetry measure used and compute it from the model (P-17).

**Strongest reading.** In the model, the local slope at the top surface changes sign near 5.3 nm; the top-versus-bottom asymmetry does not reverse between 3 and 6 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3)–(5), p. 11; Fig. 1(f)
- **Would settle it:** A plot of c(z) from the fitted model for 3, 6 and 10 nm, with a stated asymmetry measure.
- **Summary:** By the paper's own Eq. (3), the surface stays more distorted than the substrate side, and the 6- and 10-nm films are top-heavy like the 3-nm one.

### F-05: Spin-current generation moves from top to bottom

**Claim (verbatim).** "Consequently, the dominant contribution to spin current generation changes from the top region of the film to the bottom region, leading to a reversal of the effective bulk SOT polarity." (p. 11)

**Internal evidence.** No model links a depth profile of SHC to a net torque: no drift-diffusion calculation, no spin diffusion length, no statement of which sign of asymmetry gives which sign of torque. Given E-08 (SHC increasing with c) and F-04, the SHC in the model is larger near the top than near the bottom at 3, 6 and 10 nm alike. Speculation, with its assumption stated: if each surface's spin accumulation is set by the SHC within a spin-diffusion length of that surface, the net torque follows SHC(top) − SHC(bottom), which Eq. (3) makes positive at every thickness, so the model would predict no reversal at all. The conclusion depends on that assumption; with a spin-diffusion length comparable to t the weighting changes, but the paper gives no calculation either way.

**Literature.** Net single-layer torque arises from a difference between the two surfaces [C-004].

**Alternatives.** Interface-generated torques, extrinsic SHE and sample-specific factors (C-07, F-01, B-03).

**Standard practice.** A transport calculation of the net torque from SHC(z) (P-12).

**Strongest reading.** A qualitative hypothesis, not derived, and not consistent with the model's own profile at 6 and 10 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: p. 11, Eqs. (3)–(5), Fig. 4(b); C-004
- **Would settle it:** A drift-diffusion calculation of the net torque from the fitted SHC(z) profile for each thickness, compared with Fig. 3(d).
- **Summary:** No calculation links the profile to a torque sign, and the model's own profile stays top-heavy at 6 and 10 nm.

### F-06: Reversal from lattice-distortion-induced symmetry breaking

**Claim (verbatim).** "but rather from lattice distortion induced symmetry breaking that modifies the conversion of spin current into a net bulk SOT, thereby controlling its polarity." (Abstract; pp. 10–11)

**Internal evidence.** The evidence is (a) the correlation of SOT sign and average c through thickness (D-08), (b) the fixed sign of the computed SHC (F-01, E-08), (c) the phenomenological profile and its surface gradient (F-02, F-03), and (d) exclusion of DMI, σz and composition gradients, given in S3–S5 (not supplied) and in an argument that does not exclude thickness-dependent composition (D-04). The structural part of the argument fails on its own terms (F-04, F-05). The 3-nm film is the least distorted on average (A-13), and the strain state is not measured (A-05, A-06). The reversal rests on one 3-nm film (B-03).

**Literature.** In a single layer the torques on the two surfaces are opposite, so a net torque is allowed whenever the surfaces differ [C-004]; here they always differ (Al above, GaAs below). Wang et al. found the net value small (at most 4% of one surface's torque) in Py controls with asymmetric interfaces, so a net interface-asymmetry torque is possible here, not established. Self-induced SOT in Co2MnGa reverses sign between crystal axes [C-005], so device orientation is a further variable (P-28).

**Alternatives.** (i) Interface-generated torques ∝ 1/t of opposite sign to a bulk term, dominating at 3 nm (C-06, C-07); (ii) a disorder- or EF-driven sign change of the spin-Hall source in the thinnest film (F-01); (iii) thickness-dependent composition or intermixing (D-04); (iv) sample-to-sample or orientation differences (B-01). None is tested by a measurement (P-8), and this is a tier-3 claim (P-12).

**Standard practice.** Separate distortion from thickness: films of one thickness with different strain, or thickness series with different caps; a measured strain profile; a quantitative torque model.

**Strongest reading.** The SOT polarity reverses between 3 and 6 nm while the average lattice constant also changes with thickness. That is a correlation through thickness, not a weaker form of the mechanism: no narrower version of the claim that lattice-distortion-induced symmetry breaking sets the polarity is established, and the paper's own model does not reproduce the reversal. The claim is headline, so the severity is Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 8, 10–11, Eqs. (3)–(5), Figs. 1(f), 3(d), 4(b); C-004; C-005
- **Would settle it:** A thickness series with a different or symmetric top interface (e.g. MgO/MCG/MgO or a changed cap), plus films of one thickness grown at different strain, each measured for SOT sign.
- **Summary:** The mechanism rests on a correlation through thickness and a model whose own asymmetry does not reverse between 3 and 6 nm; ordinary alternatives are untested.

### F-07: The distortion gradient is the key parameter

**Check.** This restates F-06 with F-03 and F-04 as its basis; it fails with them. The surface gradient at 6 nm is near zero (F-03) while the 6-nm SOT is as large as the 10-nm one, which argues against the gradient as the governing parameter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04, F-05
- **Basis:** paper: p. 11, Eq. (5), Fig. 3(d)
- **Would settle it:** As F-06, plus a monotonic relation between a measured gradient and χDL across several thicknesses.
- **Summary:** Rests on F-04 and F-05, and the near-zero 6-nm gradient with an ordinary 6-nm SOT argues against it.

### F-08: Polarity set by symmetry-dependent conversion, not SHE alone

**Claim (verbatim).** "This contrasting behavior shows that the polarity of SOT is not only determined by the intrinsic SHE, but also by its symmetry-dependent conversion into torque." (Conclusion, p. 12)

**Internal evidence.** The first half, polarity not determined by the computed intrinsic SHE alone, follows from F-01 within its limits. The second half names one mechanism among several that would produce the same contrast (F-06 alternatives).

**Literature.** As F-06.

**Alternatives.** As F-06.

**Standard practice.** As F-06.

**Strongest reading.** The SOT polarity is not set by the sign of the computed intrinsic bulk SHC alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 10, 12
- **Would settle it:** As F-06.
- **Summary:** That the computed SHC sign does not set the polarity holds; that symmetry-dependent conversion does is not shown.

### F-09: Lattice strain-controlled reversal

**Claim (verbatim).** "achieve lattice strain-controlled reversal of SOT polarity." (Abstract)

**Internal evidence.** Strain is neither varied independently of thickness nor measured (A-05, A-06); only thickness is varied, and thickness changes many other things (C-07, D-08). The film with reversed polarity has the smallest average distortion (A-13), and the 40-nm film, with a distortion between that of the 3-nm and 6-nm films, does not switch (D-07). The mechanism offered for strain control fails on its own model (F-04).

**Literature.** [C-003] reports that in Mn–Co–Ga the distortion relaxes with thickness from the thinnest film, opposite to the trend assumed here.

**Alternatives.** As F-06.

**Standard practice.** Control of strain at fixed thickness (substrate, buffer, piezoelectric strain) with the SOT sign measured.

**Strongest reading.** A thickness-controlled reversal of SOT polarity in films whose average c also changes with thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 1(f); Figs. 2, 3; p. 4; C-003
- **Would settle it:** SOT sign measured on films of one thickness with different, measured strain.
- **Summary:** The reversal is controlled by thickness; strain is neither measured nor varied independently, and the reversed film is the least distorted.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06, F-09
- Registry changes made in this phase: none
