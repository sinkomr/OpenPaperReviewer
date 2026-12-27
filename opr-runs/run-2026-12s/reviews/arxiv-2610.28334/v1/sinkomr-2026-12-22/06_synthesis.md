# Review of "Spin-wave circulation in unbounded ferromagnetic film"

| | |
|---|---|
| Paper | arXiv:2610.28334, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a magnetized 70 µm sphere held above an unpatterned YIG film lets spin waves travel between antennas that otherwise do not couple, by guiding them round a closed path. The particle-dependent transmission is well shown in two devices. In the 90° device two arrivals, whose delays differ by a factor near 3, fit travel along the short and long arcs between the antennas, and the simulation shows repeated passage. No claim fails at the Critical level. The main limitation is that the experiment does not show a full turn: the later peaks labelled as loops are not shown to stand above noise, several are much stronger than the paper's own attenuation length allows, and the 180° signal arrives about 1.7 to 2 times later than the half turn it is attributed to.

**In plain language.** A tiny magnet hovering over a thin magnetic film does let magnetic ripples reach a detector they could not reach before. The timing suggests they go round the magnet in both directions. The data do not show them going round again and again; that is seen only in the computer model.

## 2. What the paper establishes

- Transmission appears only with the particle and shifts with its height, in both devices (B-01, B-02, C-01). The particle-absent control is shown.
- At 90° the first two arrivals (about 30 to 47 ns and 100 to 137 ns) keep a ratio near 3 across five heights, consistent with the 1/4 and 3/4 arcs (B-09, B-10, B-11). The swap of the stronger direction between the two arrivals fits chiral excitation (B-08), an argument that also disfavours a triple-transit echo.
- The weak 180° signal cannot be explained by the extra damping path alone (C-03).
- Within the model, waves pass round the sphere at least twice in 400 ns and the packet spreads (D-02, D-04, D-05). The paper shows openly that the simulated pattern is not a simple azimuthal wave.
- For an ideal centred sphere the static texture is radially symmetric (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A closed, repeatedly traversed path is not measured (E-01)

The experiment shows transport along curved routes, both ways round the sphere at 90°. It does not show a wave returning after a full turn, and no spatially resolved measurement shows the route. The abstract's statement should be narrowed to that, with circulation over full loops attributed to the simulation. Imaging of a packet (for example time-resolved MOKE or BLS) would settle it.

#### I-2: Later peaks are not shown to be subsequent loops (B-12, C-08, E-03)

At 90°, faint features near 5/4 exist, but labels run to 23/4 (500 to 900 ns) with gaps in the intermediate orders. Calculation: with the paper's attenuation length of 300 µm and R = 60 µm, the 19/4 arrival (about 1790 µm of path) should be about 0.4 % of the 1/4 arrival; at 80 µm the labelled peak is about 10 %, some 30 times more. The estimate depends on the attenuation length (about 750 µm would be needed to match) and ignores spreading, which would lower the expectation further. At 68 µm the 9/4 feature is nearly half the 1/4 peak, against about 8 % expected from damping. No noise floor or peak criterion is given. At 180°, labelled peaks at 85 µm sit near 350, 575 and 860 ns, while odd multiples of the 143 ns first peak are 429 and 715 ns (at 100 µm, two weak features do fall near 5 and 7 times the first delay). The conclusion states that the loops are revealed, without the body's "possibly". Repeated sweeps, a stated noise floor and predicted delays and amplitudes for every label would settle it (Fig. 2d, Fig. 3d).

#### I-3: The route of the 180° signal is not identified (C-07, D-12)

The half turn expected by the paper's scaling is about 80 to 84 ns and the simulated one 67 ns. The measured peak is about 143 ns at 85 µm, later than the 3/4 arrival of the 90° device at 80 µm (about 120 ns). Agreement in "order of magnitude" cannot distinguish routes. The 180° antennas end 60 µm from the centre, against 50 µm in the model, and a larger radius or a refracted route may explain the delay; neither is tested. A simulated S21 for the real 180° geometry, compared in delay and spectrum at several heights, would settle it.

## 4. Minor and cosmetic points

- B-06: the text says kM increases with sphere height; the insets of Figs. 2(c) and 3(c) show it decreasing. The plotted sense is the one that fits the suggested wavelength–radius correlation (B-07).
- B-05: kM is a model value, not a measurement. Calculation: it changes by about −0.22 rad/µm per mT of assumed field, so a 5 µm error in height moves it by about 0.15 to 0.2 rad/µm.
- Height z is not defined. Fig. 1(d) agrees with a dipole estimate only if z is the gap between film and sphere bottom, while p.4 says "at z=80 µm above the YIG film".
- A-02, A-01: S11 and S22 of the 90° device peak about 0.09 GHz apart at the same height, which suggests unequal local fields at the two antennas. The GMR data on the particle are not supplied.
- A-03: that nothing is transmitted in a uniformly magnetized film is argued, not measured; the control is at zero field.
- D-01: the model's antenna ends 50 µm from the centre; the devices' end at 40 and 60 µm. Parameters are in the missing supplement.
- D-06: 976 MHz is not the largest feature of the region 2 and 4 spectra in Fig. 4(b).
- D-08: the refraction angles and inward spiral rest on analysis not shown.
- D-11: the circular estimate works for the 90° arrivals, not for the 180° delay.
- C-02: the quoted 500 MHz lies outside the quoted 70 to 140 µm window.
- C-05: partial cancellation of the two senses seems too small alone to give the observed reduction (rough estimate, factor about 3 against about 8).
- A-04, A-05: antenna dimensions are not given; the cited turn elements are not shown to be impossible to cascade.
- E-04: "an absolute first in the broad field of wave physics" is unsupported; circulating waves in ring cavities are long established [C-007, C-008], and azimuthal or ring spin-wave modes have been measured [C-005, C-006]. None is the same geometry.
- E-05: no figure of merit supports the outlook on scalable processing.
- Cosmetic: placeholder supplement URL; reference [14] lacks a venue; p.1 groups [14], an experiment, with theoretical proofs of principle; the non-reciprocity called "slight" is about a factor of 2; typographical errors ("recicprocal", "protocole", "titlted").

## 6. References

[41] supports the time-domain method, though the processing choices it discusses are not reported. [29] supports the 90° turn. [14] supports chiral excitation and is an experiment. The supplement [37] could not be read because it was not supplied. The particle data sheet [35] was not reached.

## 7. Methods

The particle-absent control and two device geometries are sound. Acquisition and FFT settings, noise floor, height definition and uncertainty, centring and simulation parameters are not stated. Delays agree between estimate, simulation and measurement for the 1/4 arrival, less for 3/4, and not for 1/2. There is no data or code statement.

## 8. What would settle the open questions

1. (Smallest set for the Major issues) Repeated sweeps with a stated noise floor and FFT settings, and predicted delay and amplitude for each labelled peak.
2. A simulated S21 for the true 90° and 180° antenna positions, against height.
3. Time-resolved imaging of a packet going round.
4. Particle reversal (S12 and S21 should swap) and an absorber on one arc.
5. The supplement, the definition and uncertainty of z, raw S-parameters and the MuMax3 script.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: radial texture lets waves loop | established |
| B-01: transmission only with particle, 90° | established |
| B-10: arrivals are 1/4 and 3/4 turns | established |
| C-01: transmission only with particle, 180° | established |
| D-02: simulated waves loop at least twice | established |
| E-01: experimental guiding onto a closed path | established in part |

"Established" for B-10 is at Medium confidence: it rests on timing, simulation and an amplitude argument, not on imaging.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Radial texture lets waves loop | 2 | Supported | — | Medium |
| A-02 | Symmetry of the real particle | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | No transmission when uniformly magnetized | 2 | Unsupported | Minor | Medium |
| A-04 | Antenna wavevector response | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Earlier methods cannot close a path | 1 | Partially Supported | Minor | Medium |
| B-01 | Transmission only with particle (90°) | 2 | Supported | — | High |
| B-02 | Frequency rises as particle approaches | 1 | Supported | — | High |
| B-03 | Height and frequency range | 1 | Supported | — | High |
| B-04 | Peaks below the k0 expectation | 1 | Supported | — | Medium |
| B-05 | kM about 0.2 rad/µm | 2 | Partially Supported | Minor | Medium |
| B-06 | kM increases with height | 2 | Contradicted | Minor | High |
| B-07 | Wavelength scales with radius | 2 | Partially Supported | Minor | Medium |
| B-08 | Non-reciprocity from chirality | 2 | Supported | — | Medium |
| B-09 | First two delays | 2 | Supported | — | Medium |
| B-10 | Arrivals are 1/4 and 3/4 turns | 3 | Supported | — | Medium |
| B-11 | DE estimate of 1/4 turn | 2 | Supported | — | Medium |
| B-12 | Later peaks are further loops | 3 | Unsupported | Major | Medium |
| C-01 | Transmission only with particle (180°) | 2 | Supported | — | High |
| C-02 | Window of maximum amplitude | 1 | Partially Supported | Minor | Medium |
| C-03 | Damping does not explain weak signal | 2 | Supported | — | Medium |
| C-04 | Near-reciprocity at 180° | 1 | Supported | — | Medium |
| C-05 | Cancellation of the two senses | 2 | Unsupported | Minor | Medium |
| C-06 | First broad peak 90–140 ns | 1 | Supported | — | Medium |
| C-07 | 180° peak is the half turn | 2 | Unsupported | Major | Medium |
| C-08 | Later 180° peaks are loops | 3 | Unsupported | Major | Medium |
| D-01 | Simulation reproduces experiment | 1 | Partially Supported | Minor | High |
| D-02 | Simulated waves loop twice | 2 | Supported | — | Medium |
| D-03 | Simulated vs measured delays | 2 | Supported | — | High |
| D-04 | Alternating amplitude in simulation | 1 | Supported | — | Medium |
| D-05 | Packet spreads and distorts | 1 | Supported | — | High |
| D-06 | 976 MHz is the peak | 1 | Partially Supported | Minor | Medium |
| D-07 | Wavelengths near excitation | 1 | Supported | — | Low |
| D-08 | Refraction and inward spiral | 2 | Cannot Evaluate | Minor | Medium |
| D-09 | Simulated 180° signal source | 2 | Supported | — | Low |
| D-10 | Longer wavelength at larger height | 2 | Supported | — | Low |
| D-11 | Circular estimate adequate | 2 | Partially Supported | Minor | Medium |
| D-12 | Measured 180° signal source | 2 | Unsupported | Major | Medium |
| E-01 | Experimental closed-path guiding | 3 | Partially Supported | Major | Medium |
| E-02 | Delays for both senses | 2 | Supported | — | Medium |
| E-03 | Measured subsequent loops | 3 | Unsupported | Major | Medium |
| E-04 | Absolute first in wave physics | 3 | Unsupported | Minor | Medium |
| E-05 | Advances scalable processing | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Devolder, G. Talmelli, S. M. Ngom, F. Ciubotaru, C. Adelmann, C. Chappert, Measuring the dispersion relations of spin wave bands using time-of-flight spectroscopy, Physical Review B 103, 214431 (2021) | full_text | confirmed |
| C-002 | A. Vansteenkiste, J. Leliaert, M. Dvornik, F. Garcia-Sanchez, B. Van Waeyenberge, The design and verification of MuMax3, AIP Advances 4, 107133 (2014) | full_text | confirmed |
| C-003 | K. S. Weber, L. Temdie, V. Castel, T. Reimann, M. Lindner, C. Dubs, Y. Henry, M. Bailleul, V. Vlaminck, Micrometer-sized magnonic three-port rectilinear circulator (2026) | full_text | confirmed |
| C-004 | J. Klima, O. Wojewoda, V. Roucka, T. Molnar, J. Holobradek, M. Urbanek, Zero-field spin wave turns, Applied Physics Letters 124 (2024) | full_text | confirmed |
| C-005 | K. Schultheiss, R. Verba, F. Wehrmann, K. Wagner, L. Korber, T. Hula, T. Hache, A. Kakay, A. A. Awad, V. Tiberkevich, A. N. Slavin, J. Fassbender, H. Schultheiss, Excitation of whispering gallery magnons in a magnetic vortex, Physical Review Letters 122, 097202 (2019) | full_text | confirmed |
| C-006 | F. Vilsmeier, T. Taniguchi, M. Lindner, C. Riedel, C. Back, Spin wave propagation in a ring-shaped magnonic waveguide (2025) | full_text | confirmed |
| C-007 | R. Fleury, D. L. Sounas, C. F. Sieck, M. R. Haberman, A. Alu, Sound isolation and giant linear nonreciprocity in a compact acoustic circulator, Science 343, 516 (2014) | abstract | confirmed |
| C-008 | W. Bogaerts, P. De Heyn, T. Van Vaerenbergh, K. De Vos, S. Kumar Selvaraja, T. Claes, P. Dumon, P. Bienstman, D. Van Thourhout, R. Baets, Silicon microring resonators, Laser & Photonics Reviews 6, 47 (2012) | abstract | confirmed |
| C-009 | B. A. Kalinikos, A. N. Slavin, Theory of dipole-exchange spin wave spectrum for ferromagnetic films with mixed exchange boundary conditions, Journal of Physics C 19, 7013 (1986) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (GMR data, MuMax3 parameters, frequency dependence, wavefront rotation) was not supplied.
- No raw data: delays and amplitudes were read from figures (about ±3 to 5 ns).
- The dispersion and attenuation recomputations use assumed values (µ0Ms = 0.176 T) and a formula applied from recollection [C-009]; the attenuation argument uses the paper's own 300 µm.
- [35] was blocked by the session's network settings; references cited only as background were not opened.
- [C-007] and [C-008] were read as abstracts or summaries.
