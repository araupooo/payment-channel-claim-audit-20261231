# Threat Model

Assets: channel balance, cumulative claimed amount, channel ID binding, expiry and settle-delay timing.
Threats: replay of an older lower claim, cross-channel claim reuse, over-claim beyond balance, claim after expiration, premature close during settle delay.
Mitigations modelled: monotonic cumulative amounts, ID-bound authorization digest (SHA-256 full hash in log), balance cap, expiry check, settle-delay check. Synthetic model; no keys, no live funds.
