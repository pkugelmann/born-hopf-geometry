# Paper I-A — audit closure merged into framework v4.035

**Current source:** `Paper1A-Geometry-v5_206.tex`, SHA256 `3fdb4b4c1591c374605058e624be6a511df2129c2a81293c42fb7a24794145e6`.  
**Authoritative source parent:** uploaded `Paper00-PapersMinimal-v4_034.zip`, SHA256 `07e34156180ef636f1a08a8f5c119bb34866b5ef386c9148f6bc2ea774ccaf92`, containing I-A v5_205.  
**Merged progress:** the full v5_202 audit and independently verified v5_204 repair from the earlier assistant branch; its exact archives remain separately identified in the merge receipts.  
**Classification:** **FULLY_AUDITED — WITHOUT_CONFIRMED_OPEN_GAPS**, within Paper I-A's stated mathematical scopes.  
**Registered issues:** three `RESOLVED`, one `INVALIDATED`; zero confirmed open issues.  
**Current companions:** DAGAtlas v2.030, audit layer `DAG/AuditLayer/Paper1A-v1_11/`, ProofChainAudits v1.99 and S3StructureNetwork v1.53.

## 1. What this merge establishes

The user directed that the latest uploaded v4.034 be the base and that the completed Paper I-A audit and repairs be merged into it. That archive belongs to a different v4.033 branch from the earlier repaired release. Its Paper I-A v5_205 document body exactly matches the unrepaired v5_203 body. The four previously verified source edits therefore apply directly. The merged v5_206 document body is byte-identical to the reviewed v5_204 body.

The first-linear Hermitian POVM proof is corrected. The invariants table explicitly defines the Clifford carrier dimension and cites its exact current owner. Both Berger summary rows distinguish the primary right-invariant metric from its opposite left-invariant copy under inversion. The already removed obsolete reference remains absent. The detailed dispositions and proof are given below.

All newer v4.034 mathematics is retained. In particular, every other current manuscript is taken from the uploaded v4.034 rather than the older repaired branch. The merge changes those 30 peer files only at their shared macro include and version metadata. Their mathematical document bodies are byte-identical to v4.034. The latest geometry-to-particle source integrations, candidate-route statuses, scope restrictions and historical evidence remain in the successor archives.

This is source-matched transport of a completed audit with exact installed-source verification. It does not claim to repeat an independent audit of unchanged mathematics or to audit the newer unrelated particle, dynamics or cosmology constructions. No theorem conclusion is weakened, hypothesis strengthened, axiom added or physical observable selected by the merge.

## 2. Complete issue dispositions

### BH-IA-V202-001 — resolved by a complete first-linear POVM proof

**Object:** `p1:thm:scalar-band-evaluation-povm`. The statement remains unchanged. The installed proof is at lines 4881–4924 in v5_206; the original mismatch is retained in the historical v5_202/v5_203 evidence.

The paper's Hermitian pairing is linear in its first argument. For the complete finite scalar band and probability Haar measure,

\[
\langle f,g\rangle=\int_{S^3}f(x)\overline{g(x)}\,d\mu_H(x).
\]

The original printed proof instead used the reversed integrand \(\overline f g\). The admissible degree-zero witness \(f=1,g=i\) distinguishes them: the declared pairing is \(-i\), whereas that original integrand integrates to \(+i\). This was a failure of the printed step, not a counterexample to the operator theorem.

The repaired proof fixes the reproducing-vector convention explicitly:

\[
f(x)=\langle f,K_{m,x}\rangle,
\qquad
(|K_{m,x}\rangle\langle K_{m,x}|)g
=\langle g,K_{m,x}\rangle K_{m,x}.
\]

For every Borel set \(B\), it consequently gives

\[
\langle f,E_m(B)g\rangle
=\int_B f(x)\overline{g(x)}\,d\mu_H(x).
\]

An orthonormal-basis expansion makes the kernel family smooth and finite dimensional, so its integral is countably additive. Taking \(g=f\) proves positivity, and taking \(B=S^3\) proves normalization. For the unitary scalar action \((U_hf)(y)=f(h^{-1}y)\), the reproducing identity yields \(U_hK_{m,x}=K_{m,hx}\); Haar invariance then gives \(U_hE_m(B)U_h^{-1}=E_m(hB)\). Finally, because each embedding coordinate is real valued,

\[
\left\langle f,\left(\int x_aE_m(dx)\right)g\right\rangle
=\int x_af\overline g\,d\mu_H
=\langle f,\Pi_m^{\rm sc}M_{x_a}\Pi_m^{\rm sc}g\rangle.
\]

Thus positivity, normalization, Spin(4) covariance and all four coordinate moments follow for every complete scalar band, including \(m=0\). Both orientations of the complex-constant regression now agree. Exact degree-one controls also verify the normalization matrix, a nontrivial Spin(4) action, positivity and all coordinate moments in a complex orthonormal basis. These finite controls supplement the general proof rather than replacing it.

**Downstream scope:** the verified direct scalar-band export in current Paper II-C v2_202, lines 4956–4967, consumes these valid operator identities. Additional later II-C mentions and information-rank uses are separately located in the successor interface records without claiming a fresh audit of those theorems. The following full-\(\mathcal H_1\) linear-POVM theorem is a different construction; source proximity alone is not a proof edge.

**Remaining obligation:** none for this registered proof error. The source theorem's status is upgraded on the strength of the installed, independently checked proof. The historical failed pairing step remains recorded as inconsistent on its historical source; it is not rewritten into a successful old proof.

### BH-IA-V202-002 — resolved linkage, now explicit in the source

**Object:** `p1:tab:invariants-summary`; carrier rows at lines 5120–5121 and explanatory notes at 5129–5137. The current imported owner is Paper I-B v1_56, `p1:thm:hopf-clifford-finite-carrier`, with its label at line 5819.

The table note now defines

\[
r_{\rm HC}:=\dim_{\mathbb R}\mathrm{Cl}_{\rm car}=8,
\qquad
\overline{\mathrm{Cl}}_{\rm car}:=
\mathrm{Cl}_{\rm car}/\mathbb R1,
\]

where the second expression is expressly a real vector-space quotient. The dimension check is \(1+3+3+1=8\), followed by removing the one-dimensional scalar line to obtain seven, and \(8(8-1)=56\). The two real Clifford sign conventions remain distinct algebras with the same underlying dimension.

The earlier audit resolved the missing precise DAG import. The present repair additionally makes that definition and owner citation visible to the reader. It imports only the dimensional clause; it does not identify a physical \(K_{56}\), certify the entire Paper I-B theorem, or impose a further realization premise.

**Remaining obligation:** none for this dimension-linkage issue.

### BH-IA-V202-003 — allegation remains invalidated; both tables clarified

**Objects:** the Berger rows at lines 4394–4395 and 6124–6125; their existing mathematical support is `p1:prop:marked-hopf-inversion-transport`.

Both rows now read **“Right-invariant Hopf rescaling; opposite left-invariant copy by inversion”** and cite the inversion proposition. The fixed primary coframe is right invariant. Away from the round member, a literal assertion that the same primary metric is left invariant would be false. The exact control at radius one and \(\varepsilon=2\), rotating the vertical imaginary quaternion to a horizontal direction, changes a squared norm from four to one; the round control preserves it.

The old table placed its wording under an emergence descriptor, and the existing inversion theorem already supplied the opposite left-invariant family. The original mathematical allegation was therefore invalidated. This clarification does not retroactively turn it into a refuted theorem or a newly repaired mathematical gap. Both the rejected stronger reading and the valid source reading remain in the record.

**Remaining obligation:** none. Canonical status remains `INVALIDATED`.

### BH-IA-V183-001 — historical reference issue remains resolved

The obsolete comparison label `p1b:der:g05:s28` remains absent from v5_206. The self-contained inversion proof remains unchanged. Current local references and the new precise cross-paper dimension reference resolve to their actual owners.

The supplied source had already fixed this historical issue before the present repair. This release verifies that resolution; it does not claim a new mathematical repair for it.

**Remaining obligation:** none.

## 3. Preservation and source identity

Independent balanced-source comparison checks all 175 formal-object statements and 127 proof associations. Every statement is unchanged. Relative to v4.034, 126 proofs are unchanged; the sole altered proof is the scalar-band POVM proof above. Of the 33 supplementary groups, 30 are unchanged and three contain the authorized table clarifications. All 260 source labels remain. The installed source has 7,151 lines and 169 reference occurrences: 168 local and one precise external dimension reference. All 96 bibliography keys remain.

The formal inventory is 65 theorems, 36 propositions, 23 corollaries, three lemmas, seven definitions, 40 remarks and one convention. The evidence-backed statuses remain **125 VERIFIED, two VERIFIED-CONDITIONAL, 40 REPRODUCED and eight FORMALIZED**. The update preserves the distinction between verified theorems, reproduced results and formalized definitions or remarks.

The exact repair ledger records old and replacement text, application offsets, source hashes and line mappings. Reversing every logged edit reconstructs each of the 31 uploaded v4.034 root files byte-for-byte. Current Paper I-A's document body is exactly the previously reviewed repaired body. Shared macro v2_245 and prior reviewed v2_244 have identical nonmetadata content after normalizing only external-reference basenames; v2_246 likewise changes registry basenames and a provenance comment only. This check includes the mathematical definitions and package configuration used by I-A. The bibliography remains the identical `Born-v6_62.bib`.

The imported I-B dimension clause and the three located II-C interfaces are bound to their current source hashes and exact slices. The I-B owner label remains at line 5819 in current v1_56. The direct II-C export is at lines 4956–4967 in v2_202; the two additional interfaces remain separately located and unaudited, with their existing conditions. No whole-paper I-B or II-C verification follows from these interface checks.

All earlier full-audit boundaries remain, including the distinct carrier dimensions 15, 43 and 225, the TT and Rarita–Schwinger sectors, Berger cap and collapse domains, the holomorphic degree-zero endpoint and opposite-handedness contact/fibration restrictions. There is no assertion of unrestricted tensor closure or a new apparatus or occurrence selector.

## 4. Shared registry and compiled release

The central macro fixes the current AUX and PDF basenames. To keep those references consistent, Macros v2_245 advances once to v2_246, and each of the 31 current manuscript stems advances once. All roots load the same shared macro. Cross-paper imports remain AUX-only; actual expanded-input records check logical self-exclusion and the restricted import profiles.

The release contains separately rebuilt PDFs, a synchronized current AUX bank, an inventory, source and PDF hashes, a current source manifest and a reversible edit ledger. The build record gives the actual sweep count, successful pass count, page total, reference convergence and font or layout warnings. The changed I-A pages receive a separate visual review. These build and navigation checks support the release; they are distinct from mathematical proof verification.

## 5. Atlas merge and current authority

The uploaded DAGAtlas v2.029 is the authoritative parent for unrelated branches. Its v1_37 positive-route compiler and latest geometry-to-particle integration remain available byte-for-byte. The earlier repaired atlas v2.028 is a separately hash-identified progress input. The new Paper1A-v1_11 layer merges the completed audit history, current source bindings, corrected proof route and all four issue dispositions. The historical failed proof step remains inconsistent on its historical source and cannot become a valid current route by a filename update.

The current dispatcher preserves exact inherited scope authorization and delegates unrelated reviewed slices to the uploaded v1_37 compiler using the new source-binding configuration. Candidate edges remain candidates, navigation edges remain navigation, and a source locator update does not authorize a proof. Current source witnesses are reanchored from exact preserved text. The canonical assumption identities and first origins remain intact; no new mathematical assumptions are introduced merely to express the merge.

The successor proof-chain audit collection preserves every historical report and all completed repair evidence. The successor S3 network preserves the latest navigation graph and its roles, conditions and candidate statuses while updating current source/PDF locators and the exact I-A closure. Final archive readback, scoped query controls and independent release receipts are recorded separately.

**Completion scope:** the completed Paper I-A repairs and audit are merged into the latest uploaded framework. All four registered I-A issues are disposed of, with zero confirmed open gaps in that audited scope. Other papers retain their own source and authorization scopes.

## Evidence references

- `Paper1A-RepairSourceEditLedger-v1_2.json` and `Paper1A-RepairRootMap-v1_2.json`: all exact reversible source edits and current root names.
- `Paper1A-FiveSourcePreservation-v1_1.json`: per-statement and per-proof comparison across original, repaired and latest sources.
- `Paper1A-MacroSemanticIdentity-v1_1.json`: mathematical macro and package identity from the reviewed repair to the latest uploaded base.
- `Paper1A-CurrentImportedInterfaces-v1_1.json` and the installed merge certificate: exact current owner and consumer slices.
- Preserved `Paper1A-POVMRepairVerification-v1_1.json`, exact complex-degree controls and adversarial verification: full general proof and independent repair evidence.
- Current `GapRegistry.json`, `AdjudicationHistory.json`, interface records and release-validation certificates in `DAG/AuditLayer/Paper1A-v1_11/`.
- Preserved reports `Paper1A-ProofChainAudit-v1_11.md` and `Paper1A-ProofChainAudit-v1_12.md`: complete historical audit and earlier repair closure.
- `Paper00-BuildVerification-v1_69.json`, current PDF review and final merge release certificates: compiled-source, archive and graph verification.
