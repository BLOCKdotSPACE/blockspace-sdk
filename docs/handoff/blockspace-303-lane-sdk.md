# Backlog run blockspace-303-lane-sdk

| Key | Outcome | PR | Jira status |
| --- | --- | --- | --- |
| BLOCKSPACE-303 | landed | #17 | To Do, `[Review]` |

## Decisions and revert paths
- BLOCKSPACE-303: the e2e inscribe payment test waits until the batch lists the payment
  (or leaves `pending`), not for a confirmation. It asserts the paid `value_sats`
  covers `total_required_sats`. Revert: revert commit `1580edf`.
- Details: [blockspace-303-lane-sdk/BLOCKSPACE-303.md](blockspace-303-lane-sdk/BLOCKSPACE-303.md).

## Pending live steps
### BLOCKSPACE-303
1. Move the scheduled test monitor's `blockspace-sdk` pin to `93ea289` or later and deploy it.
   The exact commands are in the Jira ticket.
2. After the next hourly end-to-end run, check that
   `test_inscribe_batch_sees_its_payment` passes on testnet4 and signet.

## Checks on the combined tree
`just test` and `pytest -m "not e2e and not integration"` passed, `test_writes.py` collects,
and CI on #17 passed. The end-to-end test itself has not been run.

## Follow-ups
None beyond the pending steps.
