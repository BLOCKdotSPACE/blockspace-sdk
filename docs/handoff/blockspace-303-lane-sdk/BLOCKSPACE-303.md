# BLOCKSPACE-303: the e2e inscribe payment test no longer waits for a block

## What
`python/tests/e2e/test_writes.py::test_inscribe_batch_sees_its_payment` waits until the
batch's `payments` list holds the treasury txid (or the batch has left `pending`), then
asserts the status is not `failed` and the paid value covers `total_required_sats`.

## Why
The ledger lists a payment as soon as it is seen, unconfirmed, but moves a batch from
`pending` to `funded` only at 1 confirmation. The old test waited 300 s for the status to
change, so it passed only when a test-network block landed in that window.

## Decisions
- Assert on `payments`, not status: it is what the test name says, and needs no block.
- Default `wait_for` timeout (180 s): covers the ledger's 30 s reconcile poll with margin.
- The value is `value_sats` (the generated model has no `amount`), summed over the txid's outputs.

## Revert
Revert the commit; test-only change.

## Checks
- `just test-python` (mypy + unit tier): passed.
- `pytest -m "not e2e and not integration"`: passed.
- `pytest --collect-only -q tests/e2e/test_writes.py`: 34 tests collected, including this one.
- `ruff check` on the file: one I001 (import order) on lines this change does not touch;
  the repository has no ruff configuration and CI does not run it.
- The e2e test itself was not run: it needs treasury credentials and spends test coins.

## Pending live steps
None.
