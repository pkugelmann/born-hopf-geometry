# Paper I-C — source-matched proof-chain repair audit v1_10

**Current source:** `Paper1C-FLACGeometry-v1_63.tex`, SHA-256 `41d9f8a53b9e274a029129f22e397f32d4cb585090f3ae3f0d0b40738e838d65` in `Paper00-PapersMinimal-v4_039.zip`.
**Parent:** I-C v1.62 in v4.038. **Earlier full review:** I-C v1.60, 605 formal objects and 471 proofs.
**Current source:** 1,467 labels and 479 printed proofs. Exactly 23 labels and eight proof environments were introduced after v1.60 and are not covered by the old full E3/E4 claim-by-claim review.
**Review class:** `TARGETED_REPAIR_VERIFIED__OLDER_EVIDENCE_SCOPE_PRESERVED__POST_V160_FULL_AUDIT_OPEN`.

## Issue dispositions in current source

| Issue | Current source label/line | Disposition and source-level reason |
|---|---|---|
| `BH-IC-FLAC-V160-NORM-0001` | `cor:v113-helicity-flux`:5978 | **Repaired.** Real Berry flux $b_s=s$ is distinguished from geometric $c_1(L_s)=-s$ under the controlling convention. Two-axis $c_2=-2\epsilon$ retained. |
| `BH-IC-FLAC-V160-NORM-0002` | `thm:v118-five-PVM`:10283 | **Repaired.** $2^{-5}$ determinant is of raw PVM contrasts; inverted Clifford basis determinant magnitude is $1$. |
| `BH-IC-FLAC-V160-DOMAIN-0001` | `thm:v118-Duhamel-transfer`:10580, `thm:v120-moving-leakage`:11323 | **Repaired.** Both estimates integrate actual interval $[\min(0,t),\max(0,t)]$; full Hamiltonian and time ordering retained. |
| `BH-IC-FLAC-V160-REF-0001` | `prop:adoption`:12469 | **Repaired.** Malformed reference restored to `def:v119-native-sufficiency`. |
| `BH-IC-FLAC-V160-READOUT-0001` | `p1c:thm:v130-invariant-one-step`:14991 | **Repaired.** Unnormalized CP output weights distinguished from probabilities; $\Psi_C^*(I)\le I$, compressed condition, and invariant-preparation $\kappa\le1$ are separate domains. |
| `BH-IC-FLAC-V160-SIGN-0001` | `p1c:thm:v139-rooted-resolvent`:19476, `p1c:thm:v139-moment-c3`:19576 | **Repaired.** $X_G^\dagger$ source factor and $\omega^{-k}$ Fourier phase correct residues. The raw moment statement and even moments survive. |
| `BH-IC-FLAC-V136-EV-0001` | Whole-paper v1.60 ledger; current labels listed in `PostV160Labels.json` | **Closed at older reviewed v1.60 scope; not promoted to blanket current v1.63 E3/E4.** |

## Additional domain clarification

The five-dimensional flag's normal is Hodge-star determined by its two oriented planes. Reverse $SU(3)$ links ensure the QCD hopping stencil is Hermitian when Kadison--Schwarz is used. The nested moving-ground connection distinguishes the geometric off-diagonal term from the least additive correction to an arbitrary reference Hamiltonian. All are **mathematical domain clarifications**, not new actual physical actions.

## Independent evidence and source preservation

Four source-independent/exact scripts were rerun: helicity convention, signed-time/PVM/event, rooted-residue orientation, and CP normalization/observable cross-check. Each returned success. All v1.62 labels and 479 proof environments survive the patch; no prior formal theorem label removed. No action source, occurrence, detector or irreversible rate is inferred from the comparison results.

The old complete repair package's **400 new arguments** and **75 prior certificates** are retained as immutable v1.60-bound evidence. See `Paper1CRepair-v1_1/` and the exact current-source ledger, source diff and scope report in `Evidence/Paper1CRepairIntegration-v1_1/` in PapersMinimal.

## Remaining audit boundary

The post-v1.60 additions (23 labels, including finite Pauli-current and generic ordered-current geometry) have not received the same complete independent E3/E4 audit. Their omission from this targeted repair audit is an evidence-scope limitation, not an asserted mathematical counterexample. The original paper's physical realization and calibration hypotheses continue to be conditional where they are actually consumed.
