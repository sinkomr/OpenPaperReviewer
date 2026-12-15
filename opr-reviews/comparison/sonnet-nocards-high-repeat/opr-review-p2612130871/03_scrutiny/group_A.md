# Group A: Sample, structure and magnetic state

### A-01: Growth and composition

**Check.** The growth route, substrate, thickness, composition (x = 0.14 by ICP) and capping are described in ordinary terms and match the film used throughout. No uncertainty is given on x or on the 30-nm thickness and no thickness calibration (for example reflectometry) is described, but nothing later in the paper depends on a value more precise than "30 nm" or "x = 0.14" except where composition is compared with other work (A-05, F-06; P-3, P-5).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: X-ray diffraction and out-of-plane kagome orientation

**Claim (verbatim).** "Room-temperature X-ray diffraction confirms the hexagonal D019 phase with a predominant (022̄0) reflection alongside the MgO substrate features (Fig. 1b), which indicates an out-of-plane kagome orientation with the (0001) planes normal to the substrate surface [29]." (p. 2)

**Internal evidence.** Fig. 1b is a single theta-2theta scan on a log scale. The film peak near 2theta of about 39 degrees is assigned (022̄0); for a hexagonal cell with a of about 5.4 Å, d(02-20) of about 2.34 Å gives about 38.5 degrees for Cu Kα (see 07_verification.md, numbers), so the assignment is plausible, but the radiation, the lattice parameters and the peak positions are not stated. The 2theta window overlaps the MgO (220) substrate peak, so any film reflection under it is not separable. The scan establishes out-of-plane texture; it does not show phase purity beyond the labelled peaks, in-plane alignment (no phi scan or pole figure), mosaic spread (no rocking curve) or the absence of the tetragonal ferrimagnetic phase that Mn3Ga can form (the same group's earlier work on Mn3Ga/Pt, [23], concerned samples "with multiple magnetic phases" [C-011], abstract only).

**Literature.** [29] (Raju et al.) is cited for the epitaxial orientation; it was not reachable beyond its record (C-018, unverified).

**Alternatives.** A mixture of orientations or phases would still show the (02-20) reflection; the weak (02-23) peak the paper itself invokes for "minority tilted grains" shows that the film is not a single orientation.

**Standard practice.** Epitaxial-film papers normally add a rocking curve and an in-plane phi scan, especially when the later analysis assumes a single in-plane c-axis direction (P-25).

**Strongest reading.** The film is predominantly (02-20)-textured hexagonal Mn3Ga normal to the substrate, with a minority of tilted grains. In-plane alignment and phase purity are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-011; C-018
- **Would settle it:** an in-plane phi scan and a rocking curve of the film reflection.

### A-03: Strong in-plane uniaxial anisotropy

**Check.** Fig. 2c and 2d show very different responses in the two configurations (hysteretic and saturating versus linear without saturation to 7 T), and Fig. 2c-d shows Eeven near zero for c along y, all of which agree with a film in which the c axis lies in a single in-plane direction with a strong easy-plane/hard-axis contrast. No magnetization, in-plane XRD or anisotropy field is given, so "strong" and "uniaxial" are inferred. The 0.4-T coercive field is more than eight times that of crystals ([28] C-006: below 0.05 T, kagome-plane magnetization "almost isotropic"), which shows that the film's in-plane behaviour is not simply that of the bulk. The reading "responses can be compared directly in a single film" holds for the two orientations used.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d; C-006
- **Would settle it:** M(H) curves of the film for both field directions and an in-plane phi scan.

### A-04: Néel temperature

**Check.** TN near 470 K is an established bulk figure; the source opened in this run that gives a value, [43] (C-002), reports TN of about 430-480 K for hexagonal Mn3-xGa depending on composition. The cited [27] (C-010) contains no TN value in the text read, and [26] was not opened (C-020, record only). Nothing in the paper depends on the exact value, only on order being present at 300 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Octupolar order retained to cryogenic temperature

**Claim (verbatim).** "can retain its antichiral octupolar order down to cryogenic temperatures [28, 29]" (p. 1)

**Internal evidence.** Not measured on the film. All main data are taken at 10 K and the paper itself later says that "magnetoelastic distortion and spin reorientation ... partially suppress the anomalous Nernst transport below 190 K" (p. 4), which is in tension with unqualified retention of the same order at 10 K.

**Literature.** [28] (C-006, Mn2.4Ga crystals) reports a large anomalous Hall conductivity at 10 K (about 530 Ω-1cm-1), consistent with retained Berry-curvature transport, and a very small tilt toward c at 10 K. [27] (C-010, Mn3Ga) reports coplanar structure above 100 K but, below it, a topological-like Hall effect ascribed to "a small component of spin cant towards c axis" after a distortion below about 170 K. [43] (C-002) reports, for Mn-rich compositions, a low-temperature instability with metamagnetism and "ferromagnetic-like behavior", and a hexagonal-to-monoclinic transition near 160 K for x = 0.2; the film (x = 0.14, Mn2.86Ga) is more Mn-rich than any sample in [43]. [9] (C-007) notes spin canting toward c below about 50 K in Mn3Sn.

**Alternatives.** At 10 K the film may be in a canted, distorted or ferromagnetic-like state with a larger net moment; the 0.4-T coercivity and 34 percent remanence of the loop in Fig. 2c, more than eight times the coercivity of crystals in [28], may reflect that.

**Standard practice.** A paper whose conclusions are specifically about the octupole would show the magnetic state of the film itself at the temperatures used (P-25).

**Strongest reading.** Mn3Ga in some compositions retains a large Berry-curvature response to 10 K; whether this particular Mn2.86Ga film is in the coplanar antichiral state at 10 K is not shown and the cited literature contains caveats.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 (spin reorientation below 190 K); C-002; C-006; C-010
- **Would settle it:** M(H), M(T) and dc anomalous Hall or Nernst data on the same film from 10 to 300 K, or neutron or XMCD data.

### A-06: Octupole, Berry curvature and negligible net magnetization

**Check.** Established background: cluster-octupole theory ([3], abstract: an AFM structure "induces the AHE despite no net magnetization", C-013) and experiment ([9], C-007). For Mn3Ga the net moment is small but not negligible relative to Mn3Sn (see C-02), so "negligible" is a generalization across the family.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-05
- Registry changes made in this phase: none
