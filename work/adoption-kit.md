# Adoption kit

## Objective

Make the adoption guidance usable for first builds and work already in
motion. Include optional tools with declared requirements. Show that the
adoption loop can surface and carry forward a decision.

## Acceptance and results

- A first-slice exercise started from empty Git, installed the guide, built
  a small command with a behavior test, and recovered the next task and its
  design choice from the README and work record in a fresh clone.
- The install test covers an empty checkout, an existing instruction file,
  repeat installation, preservation of local edits, and rejection of a
  nested target.
- The HTTP tool exercises a live loopback response and rejects a missing
  marker, missing route and redirect. Early service checks exposed a risk of
  confusing a reachable instance with the instance just launched. The
  guide now says to distinguish the current result before counting it.
- The design loop names branches to explore, compares a failing variant when
  practical, and places the lesson in the next decision path. Its evidence
  can remain limited to a digital or desk study.

## Disposition

Ready for review. The exercises were self-reviewed. The first slice was
deliberately small. Repeat with a fresh operator on a real task before
drawing conclusions about routine adoption cost or how often lessons carry
forward. Use `make check` for the installer, HTTP and ledger tests.
