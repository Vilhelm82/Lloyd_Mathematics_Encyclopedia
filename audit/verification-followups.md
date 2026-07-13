# Verification Follow-ups

When a `machine-verified` artifact does not resolve, or a claim cannot be
confirmed against its cited source, the entry is **kept**; its status is
downgraded to what the remaining evidence supports (`machine-verified` →
`proved`/`demonstrated`/`conjectured` as appropriate, or `conjectured` if no
artifact survives), and a row is added below. This list is the maintainer's
cleanup queue: nothing is silently dropped, and every provisional status is
enumerated with the exact action that would upgrade it. A high count here is
a finding about evidence hygiene, not a reason to remove mathematics.

**POPULATION-PENDING** — rows below are populated from Phase 3 adversarial verification (Task 4/6).

## Row template

```markdown
## VF-003 · <entry E-NNN / claim>
claimed:     machine-verified
found:       artifact cella:research/verification/foo.py not located
now-status:  conjectured        # what the entry currently carries
to-restore:  <what would re-substantiate: locate/rebuild the artifact, or supply a proof>
```

## Rows

_(populated in Task 4/6)_
