# Reference [46]: Maiani et al., Phys. Rev. B 107, 245415 (2023)

**Why it is on the reading list.** High priority in Phase 1 | main outside support (with [21]) for D-04, the p. 3 statement that higher harmonics of the current-phase relation are the additional ingredient required for the diode effect

## 1. Record

Record check: matches. Crossref (Phys. Rev. B, vol. 107, issue 24, article number 245415, published 13 June 2023) gives the same six authors in the same order and the same title as the paper's reference list (Crossref prints a space in "superconductor– ferromagnetic"). The paper gives no article-number wording beyond "245415"; no mismatch.
Notices on the source: none found (the Crossref record has no update-to or relation entry; the arXiv listing opened shows no notice).

## 2. Access

Level reached: full text, of the arXiv preprint (arXiv:2302.04267v2, 12 Jul 2023, 8 pages), not the publisher's version of record. Read at: https://arxiv.org/pdf/2302.04267v2. The text was read through pdftotext; figures were not inspected visually, so statements about Figs. 5-7 rest on captions and main text. Whether v2 is identical to the published PRB text was not checked.

## 3. What the source reports

- System, material or population: theory only. A one-dimensional continuum BdG model of an InAs-type semiconductor nanowire with superconducting (Al) leads and a ferromagnetic-insulator (EuS) proximity exchange field h, with the junction (central region C) between two lateral regions L and R. Parameters are given as "realistic for InAs-Al-EuS". No measurement is reported.
- Method: Kwant tight-binding calculation of the quasiparticle spectrum, free energy E_J(phi) and CPR I = (2e/hbar) dE_J/dphi; harmonic decomposition E_J = sum [C_k cos(k phi) + S_k sin(k phi)]; a single-level analytic model; a semiclassical long-junction model (exchange splitting "oriented in the wire direction"). Quantum-dot and open regimes are treated.
- Conditions or regime: short junction (central region 180 nm), mu_lat = 4 meV, Delta_0 = 0.25 meV, exchange fields up to and beyond Delta. Anomalous (S_k) terms are generated only in the non-reciprocal section (Sec. II D, Figs. 6 and 7), where the spin-orbit vector kappa = (beta, alpha_z, 0) is misaligned by an angle theta_C between the central and lateral regions with a homogeneous exchange field (equivalently, a misaligned exchange field with homogeneous spin-orbit field). The text says anomalous Josephson effects "are not observed in the homogeneous case".
- Main results: (i) with a nonzero exchange field the junction goes through 0, 0', pi', pi phases; near the 0'-pi' crossing the fundamental harmonic vanishes and the second harmonic dominates. (ii) If time-reversal and inversion symmetry are not both broken, E_J(phi) = E_J(-phi) and the S_k terms are absent; "These anomalous components are necessary for phi0 junctions and the diode effects." (iii) With non-collinear spin-orbit/exchange fields the CPR is non-reciprocal and the diode efficiency reaches about 30% close to the 0-pi transition, where the CPR has "a characteristic form I(ϕ) ∼ sin(ϕ − ϕ0 ) + cos(2ϕ)". (iv) The temperature dependence of the efficiency is attributed to "an interference process of the different CPR harmonics [32]", where [32] is the Seoane Souto et al. PRL (the paper's [47]). (v) At higher temperature the CPR becomes sinusoidal.
- Limitations its authors state: the model is a simplified one-mode model ("Despite the model's simplicity ..."); Coulomb repulsion is not included; the semiclassical analysis is stated not to meet the assumptions of the numerical model; the exact fate of the anomalous effect in the homogeneous case needs further spin-rotation-symmetry-breaking ingredients (they cite other works).

What it says about phi0 and field orientation: phi0 and non-reciprocity both come from the S_k components. The exchange field is a constant vector in each region; the diode mechanism needs non-collinearity between the spin-orbit direction and the exchange field (or between regions). No axial or perpendicular laboratory field direction is assumed in the main text; the semiclassical appendix uses a splitting along the wire. The paper does not state a general theorem that a phi0 shift alone gives no diode effect and that higher harmonics are therefore required; that conclusion is implicit in the model (a single sin(phi - phi0) term is reciprocal in magnitude) and is stated by [47]. It also says nothing about how a phase is extracted from an interferometer pattern.

Supporting quotation: "These anomalous components are necessary for ϕ0 junctions and the diode effects." (Sec. I, p. 3, after Eq. 6)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3: "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]." | In spin-orbit-coupled junctions, nonreciprocity is tied to anomalous phase shifts and needs higher harmonics in addition | D-04 (and, through D-04, D-01) |

## 5. Alignment

- Same system, material or population? Close in materials: [46] models InAs/Al/EuS nanowire junctions, the paper's platform. The paper's device is a measured junction; [46] has no device.
- Same regime (temperature, scale, geometry, dose, population)? Partly. [46] reaches the diode regime only for non-collinear spin-orbit/exchange fields tuned near the 0-pi transition (efficiency up to about 30%); it does not model the paper's axial-field-driven, remanent phi0 or its gating, and it states the anomalous response is absent in the homogeneous case.
- Same quantity? Yes for the general relation between S_k terms, harmonics and diode efficiency; [46] does not treat a measured phase offset from an interferometer.
- Experiment or theory, and does the paper treat it as the right one? Theory, cited for a general statement in "spin-orbit-coupled Josephson junctions". That is an appropriate use for a symmetry-based statement.
- Does the source report the opposite, or a null result? No. It does not contradict the statement.

## 6. Citation verdict

Supports in part. [46] shows, in a model of the paper's material platform, that non-reciprocity comes from the anomalous (sin) terms and appears together with a second-harmonic-dominated CPR of the form sin(phi - phi0) + cos(2 phi). It does not itself state that higher harmonics are required in addition to phi0 (it points to [47] for the harmonic-interference mechanism), and it does not address an axial field or a measured interferometer.

## 7. Consequence

none. The statement D-04 is consistent with [46] and is a general one; the narrower reading above is recorded for the Phase 3 file's reference notes. For B-01 (sinusoidal fit): [46] reports that the CPR is non-sinusoidal near the 0-pi transition (second harmonic dominates) and sinusoidal at higher temperature, and nothing on how a fitted interferometer phase relates to the junction phase when the CPR is nonsinusoidal. Since the paper itself invokes higher harmonics for its diode effect (D-04), the sinusoidal fit in B-01 is an assumption the paper does not test; this supports the existing scrutiny of B-01 but does not by itself change its verdict.

Citation id in the citations table: C-006

## Sources opened

**C-006**
- Full reference: A. Maiani, K. Flensberg, M. Leijnse, C. Schrade, S. Vaitiekėnas, R. Seoane Souto, Nonsinusoidal current-phase relations in semiconductor-superconductor-ferromagnetic insulator devices, Phys. Rev. B 107, 245415 (2023).
- Identifier: doi:10.1103/PhysRevB.107.245415; arXiv:2302.04267
- URL read: https://arxiv.org/pdf/2302.04267v2
- Access level: full_text (arXiv v2 preprint)
- Status: confirmed (for the narrower statement in section 6)
- Supporting quotation: "These anomalous components are necessary for ϕ0 junctions and the diode effects."

**C-161**
- Full reference: Crossref bibliographic record for Maiani et al., Phys. Rev. B 107, 245415 (2023) (Crossref REST API).
- Identifier: doi:10.1103/PhysRevB.107.245415
- URL read: https://api.crossref.org/works/10.1103/physrevb.107.245415
- Access level: metadata
- Status: confirmed (record check only; says nothing about content)
- Supporting quotation: "Nonsinusoidal current-phase relations in semiconductor–superconductor– ferromagnetic insulator devices"
