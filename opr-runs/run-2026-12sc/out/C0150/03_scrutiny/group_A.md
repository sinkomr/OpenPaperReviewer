# Phase 3: Group A, Sample and normal-state transport

### A-01: film thickness

**Check.** Fig. 1(b) is labelled 1.223 and 1.231 µm, matching 1.2 µm. The thickness of the separate 8 mm piece used for λ is not stated; same growth run is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** Cross-section SEM gives 1.22-1.23 µm.

### A-02: film is a Josephson-junction network

**Claim (verbatim).** "where tightly packed grains form a disordered network of Josephson junctions" (Abstract)

**Internal evidence.** SEM shows densely packed, columnar crystallites. The measured λ(0) = 8.8 µm is several times what a homogeneous film of this resistivity would give: with ρ ≈ 15 µΩ m (Fig. 1c) and Δ = 1.76 k_B × 3 K = 7.3×10⁻²³ J, the dirty-limit λ = (ħρ/πµ0Δ)^½ = [1.055×10⁻³⁴ × 1.5×10⁻⁵ / (π × 1.257×10⁻⁶ × 7.3×10⁻²³)]^½ m ≈ 2.3 µm (≈ 1.2 µm if Δ were set by 12.3 K). The superfluid response is thus about 14 to 57 times weaker than the homogeneous estimate.

**Literature.** Oripov et al. offer Josephson screening between grains as a possible explanation of the large λ in their granular BDD films [C-008]. Klemencic et al. argue that columnar BDD forms an intrinsic Josephson junction array [C-009].

**Alternatives.** Self-field and heating could shape the I-V curves; they would not produce the large λ.

**Standard practice.** No junction is imaged or probed individually (P-5); not needed for the claim at this level.

**Strongest reading.** A granular film behaving electrically like a weakly coupled network.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a,b); paper: Fig. 3; C-008; C-009
- **Summary:** Grains are seen; weak-link behaviour is supported by several independent signs.

### A-03: crystallite sizes

**Check.** The top view shows facets from about 100 nm to several hundred nm. No size histogram is given. The Fig. 1 caption words it as large 300-500 nm crystallites in a matrix of smaller ones, a minor difference of emphasis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a)
- **Summary:** SEM shows a broad size distribution of this order.

### A-04: carrier density

**Claim (verbatim).** "From Hall-effect measurement, we obtain a carrier concentration of 2.18 × 1027 m-3" (p. 4)

**Internal evidence.** The value is stated with no plot, temperature, field range or uncertainty.

**Literature.** Not compared with a reference.

**Alternatives.** A one-band Hall analysis of a granular film can differ from the chemical carrier density.

**Standard practice.** Hall data are normally shown (P-1, P-2).

**Strongest reading.** The authors report this value; nothing downstream uses it numerically.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no Hall data shown
- **Would settle it:** Show ρ_xy(H) with temperature and uncertainty.
- **Summary:** No Hall data are shown.

### A-05: zero-field transition

**Check.** Fig. 1(c) shows zero resistance near 3 K in zero field and the inset shows a slow decrease above it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) and inset of 1(d)
- **Summary:** Seen in Fig. 1(c).

### A-06: onset temperature 12.3 K

**Claim (verbatim).** "we define the onset temperature, Tcon ~ 12.3 K" (p. 4, Fig. 1(d) inset)

**Internal evidence.** The curves at different fields separate gradually below roughly 12 K. The number is fixed by a 0.5 % threshold, without uncertainty.

**Literature.** No outside source needed.

**Alternatives.** Normal-state magnetoresistance (weak localization or interaction effects, both present given dρ/dT < 0 at 60 kOe) would also separate the curves; nothing in the paper removes it.

**Standard practice.** Threshold dependence is not shown (P-4).

**Strongest reading.** Field-dependent resistance begins near 12 K by this criterion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d) inset
- **Would settle it:** Show R(T,60 kOe) − R(T,0) against T with its noise, and vary the 0.005 threshold.
- **Summary:** The number depends on an arbitrary threshold and includes any normal-state magnetoresistance.

### A-07: onset read as grain superconductivity

**Claim (verbatim).** "as the temperature where superconductivity starts nucleating in individual grains, whereas the final transition to the zero-resistance state at Tc0 marks the onset of global phase coherence" (p. 4)

**Internal evidence.** Zero resistance at 3 K with field-dependent resistance above it. No measurement on this film detects pairing above 3 K.

**Literature.** Ishizaka et al. saw a gap-like leading-edge shift below about 11 K in a film whose bulk T_c was 6.6 K, and suggested local superconductivity [C-006].

**Alternatives.** Normal-state magnetoresistance; superconductivity in a minority of higher-doped grains only.

**Standard practice.** A diamagnetic, Nernst or tunnelling signal would be usual.

**Strongest reading.** A resistive transition with a broad upper tail, consistent with local pairing above global coherence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-006
- **Would settle it:** A local probe or diamagnetic signal between 3 and 12 K on this film.
- **Summary:** Plausible reading; no local or spectroscopic probe of this film between 3 and 12 K.

### A-08: literature on gap closing

**Claim (verbatim).** "These observations are similar to ref. 29 where, in addition, it was observed from photoemission spectroscopy measurements that the superconducting energy gap closes at the onset temperature" (p. 4)

**Internal evidence.** Cited only.

**Literature.** Ishizaka et al. (preprint version) report a homoepitaxial (111) single-crystal film, T_c = 6.6 K, with a leading-edge shift appearing near T0 ≈ 11 K, the temperature where resistivity departs from the normal state [C-006]. That matches the statement in outline. The film is not granular.

**Alternatives.** Not applicable.

**Standard practice.** The difference of sample type should be said.

**Strongest reading.** A related BDD film showed a gap-like feature up to the temperature of the resistive onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Say that the cited film was a homoepitaxial single crystal with T_c = 6.6 K.
- **Summary:** The cited work is on a different kind of film and estimates the gap onset roughly.

### A-09: square-root conductivity

**Check.** Fig. 1(d) shows the fit on the data from 0.3 to 3 K. Beloborodov et al. give a √T correction for a 3D granular metal at T below g_Tδ [C-007]. Homogeneous disordered metals have the same form, so it does not by itself show granularity; the paper does not claim that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-007
- **Summary:** The fit follows the data below 3 K and the cited theory gives a √T term in 3D.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
