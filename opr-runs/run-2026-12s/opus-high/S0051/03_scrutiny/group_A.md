# Group A: Samples and interface engineering

Passages re-read: pp. 2–3 (interface roughness tuning), p. 3 (spin-valve section, first paragraph), p. 6 (Methods), Fig. 2 (crop at 400 dpi), Fig. 3 (crop at 400 dpi), Figs. S1, S2 (300 dpi).

### A-01: Nb roughness at two pressures

**Check.** The AFM insets of Fig. 2(c) show the two films with colour ranges of 1.1 nm (low pressure) and 13.9 nm (high pressure); a 2.1 nm vs ≈1 nm RMS difference is consistent with those ranges and with the granular texture of the high-pressure image. Single images, no scan size other than the 200 nm bar, and no uncertainty (P-3); the films are 80 nm thick, not the 160 nm device electrodes. Pressure raising roughness of sputtered Nb is standard and is the stated basis ([38], record checked only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** AFM images are consistent with ≈2.1 nm vs ≈1 nm RMS on single 80 nm Nb films; no uncertainty given.

### A-02: Roughness propagates through the stack

**Check.** The SEM cross-sections show a visibly wavy Pt/Ni/Pt barrier in rough devices (Fig. 3a, S2a,b) and a flat one in smooth devices (Fig. 3c, S1a,c), which is what conformal growth on a rough base gives. The interface roughness of the devices is not quantified, only seen at SEM resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SEM cross-sections show wavy barriers only in stacks grown on rough Nb; not quantified.

### A-03: Saturation fields 130 mT vs 90 mT

**Claim (verbatim).** "the multilayer deposited at a higher pressure exhibited a higher saturation field of approximately 130 mT, compared to the sample deposited at lower pressure, which showed a saturation field of around 90 mT." (p. 3)

**Internal evidence.** Fig. 2(c), read at 400 dpi: the two branches of the higher-pressure loop merge near 140–150 mT, those of the lower-pressure loop near 100–120 mT (±5 mT reading); both curves reach 0.98 of the 200 mT value near 150 mT, and both are normalised to 1 at 200 mT, so "saturation" is relative to the 200 mT moment. The text gives no definition of saturation field. The quoted values are within ≈15–20 mT of the closure fields read, so the ordering holds but the numbers carry an unstated uncertainty of that order. One stack per condition (P-20).

**Literature.** Not needed for the values.

**Alternatives.** A slower in-plane approach to saturation can come from a wider distribution of local anisotropy axes or pinning, not only from an out-of-plane component; this matters for A-04, not for the values.

**Standard practice.** A stated criterion (closure of branches, or a fixed fraction of Ms), Ms in absolute units, and repeat samples (P-2, P-3).

**Strongest reading.** The rough stack closes its in-plane loop at a higher field (≈140–150 mT) than the smooth stack (≈100–120 mT), in one sample each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), p. 3
- **Would settle it:** the saturation criterion and loops on repeat samples with Ms in absolute units
- **Summary:** Ordering of in-plane closure fields is visible; the 130/90 mT numbers lack a definition and differ from the read closure fields by up to ~20 mT.

### A-04: Out-of-plane magnetization component at the rough interface

**Claim (verbatim).** "This indicates additional out-of-plane component of magnetization at the rougher interface, consistent with earlier reports[39, 40]." (p. 3; abstract)

**Internal evidence.** The only evidence is the higher in-plane saturation (A-03) and the wider 10 K MR peaks (Fig. 3b vs 3d; A-07). No out-of-plane hysteresis loop, angle-dependent MR, or depth-resolved measurement is shown. One stack per condition. The same in-plane loops show remanence ≈0.73–0.75 of the 200 mT moment for both stacks (Fig. 2c), i.e. nearly identical in-plane remanence; a substantial canting of the Ni moment out of plane would normally reduce the in-plane remanence, and the data show no such difference beyond ≈0.02.

**Literature.** [39] (a calculation of interface moments in Fe, Co, Ni/Cr superlattices) and [40] (CoTbNi alloy films) were checked for record only; they are other systems. The benchmark for "canted" magnetization in the cited work [28] is a direct comparison of in-plane and out-of-plane remanence, "MrIP ≈ MrOOP ≈ 0.5Ms" [C-004].

**Alternatives.** Roughness increases anisotropy dispersion, domain-wall pinning and local demagnetizing fields; each slows in-plane saturation and broadens MR peaks without a net or systematic out-of-plane moment. Nothing in the paper separates these from an out-of-plane component.

**Standard practice.** An out-of-plane loop on the same stacks, or angle-resolved MR or magnetometry, is what demonstrates canting (P-28, P-13). Here it is needed, because the triplet mechanism (D-07) requires that component.

**Strongest reading.** The rough stack approaches in-plane saturation more slowly, which is compatible with, but does not demonstrate, an out-of-plane component.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-03
- **Basis:** paper: Fig. 2(c), Fig. 3(b),(d), p. 3; C-004
- **Would settle it:** out-of-plane M(H) loops (remanence, saturation) of both stacks, or angle-dependent MR of the devices
- **Summary:** Out-of-plane component inferred only from slower in-plane saturation in one stack each; no measurement sensitive to it is shown.

### A-05: In-plane anisotropy of the 20 nm Ni

**Check.** The in-plane first-quadrant branches retain ≈0.73–0.75 of the 200 mT moment at zero field for both stacks (Fig. 2c), which indicates an in-plane easy axis for a 20 nm Ni film, as expected from shape anisotropy. Only the first quadrant is shown and no out-of-plane loop is given for comparison, so "confirm" rests on in-plane data alone. This in-plane result sits in some tension with A-04: both stacks have the same remanence within ≈0.02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** High in-plane remanence in both stacks indicates in-plane easy axis; only first quadrant shown.

### A-06: Rough device visibly rougher in SEM

**Check.** Fig. 3(a) shows an undulating barrier and top surface; Fig. 3(c) shows flat, parallel layer lines. The same contrast holds in S1 vs S2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** SEM images show the stated contrast in roughness.

### A-07: Broader 10 K MR in the rough device

**Check.** Read from Fig. 3(b),(d): peak positions ≈−0.030/+0.025 T with FWHM ≈0.03 T (rough) vs ∓0.011 T with FWHM ≈0.015 T (smooth); peak height ≈1.3 mΩ vs ≈0.55 mΩ. The Lorentzian lines are labelled as guides to the eye, which is proper. S1 (smooth, peaks ≈±17–22 mT) and S2 insets (rough, ≈±20–30 mT) follow the same ordering, though the separation is smaller there. One device each in Fig. 3; three of each across the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Rough device's 10 K MR peaks are about twice as wide and at higher field than the smooth device's.

### A-08: Roughness introduces finite interfacial Rashba SOC at Nb/Pt

**Claim (verbatim).** "we deliberately introduced interfacial roughness to introduce finite Rashba spin-orbit coupling at the Nb/Pt interface" (abstract; pp. 2–3, Fig. 2a,b)

**Internal evidence.** The deliberate introduction of roughness is shown (A-01, A-02, A-06). That it introduces Rashba SOC rests on the argument that for a flat interface "the Rashba Hamiltonian, given by HR = αR (E × p) · σ, becomes zero because the inversion symmetry breaking field E and the electron momentum p become parallel" (p. 2). No measurement sensitive to SOC (weak antilocalization, spin-orbit torque, spin pumping, Tc vs field angle as in [42]) is presented for either stack.

**Literature.** The argument identifies the electron momentum p with the direction of the bias current. In a metal, p runs over the whole Fermi surface whatever the current direction, so E × p is non-zero for every electron with an in-plane momentum component even at a flat interface. The theory the paper itself relies on treats exactly this case: for a transversal S/F_SO/S stack that "is translation invariant in the (x, y) plane" (flat interfaces), Bergeret and Tokatly retain finite Rashba components (Eqs. 65–66) and derive the triplet condition from them [C-003]. So the premise that a flat Nb/Pt interface has no Rashba term in a vertical device is not consistent with [27]. The authors' own earlier paper makes the same premise [C-002]. The interface Rashba coupling at Nb/Pt was in fact the subject of [30], which used Pt/Nb thin films with no reported roughening [C-008].

**Alternatives.** Roughness also changes Nb microstructure (higher Ar pressure), interface intermixing and Ni anisotropy dispersion; none is separated from SOC.

**Standard practice.** A demonstration that a growth change increases interfacial SOC would compare an SOC-sensitive quantity between the two stacks (P-13). None is given.

**Strongest reading.** Rough interfaces were deliberately introduced; any change in interfacial Rashba SOC is hypothesised, and the stated reason it would be absent for flat interfaces does not hold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-01, A-02
- **Basis:** paper: p. 2, Fig. 2(a),(b); C-003; C-008
- **Would settle it:** an SOC-sensitive measurement (e.g. weak antilocalization or spin pumping) on smooth and rough Nb/Pt bilayers
- **Summary:** Roughness was introduced, but no SOC measurement is shown and the premise that flat interfaces have zero Rashba coupling conflicts with ref. [27].

### A-09: Layer thicknesses fixed at Nb 160 nm, Pt 15 nm

**Check.** Methods (p. 6) and the introduction (p. 2) give Nb 160 nm, but the Fig. 3 caption gives "Nb(120 nm)/Pt(15 nm)/Ni(20 nm)/Pt(15 nm)/Nb(120 nm)" for both devices of the headline comparison. The paper's own caption is inconsistent with "in all cases". No conclusion turns on 120 vs 160 nm, but a reader cannot tell which stack Figs. 3–4 show.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 6; Fig. 3 caption p. 4; Intro p. 2
- **Would settle it:** the actual Nb thickness of the Fig. 3/4 devices
- **Summary:** Fig. 3 caption gives Nb 120 nm for the headline devices, against 160 nm "in all cases" in Methods.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04, A-08
- Registry changes made in this phase: A-09 added (Phase 2 revision before scrutiny)
