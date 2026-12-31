# Index

| Case | Claim | Log line |
|---|---|---|
| monotonic_claim_accepted | cumulative amount increases | logs/run.log:2 |
| replay_lower_claim_rejected | older lower claim rejected | logs/run.log:3 |
| cross_channel_rejected | claim binds channel ID | logs/run.log:4 |
| over_claim_rejected | amount capped by balance | logs/run.log:5 |
| expired_claim_rejected | expiry enforced | logs/run.log:6 |
| settle_delay_enforced | premature close rejected | logs/run.log:7 |

ALL_CHECKS_PASSED at logs/run.log:8. Rerun python3 check_channel.py. Verify sha256sum -c MANIFEST.sha256.
