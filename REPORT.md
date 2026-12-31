# Payment Channel Claim Authorization Audit

Primary sources: XRPL Payment Channels documentation https://xrpl.org/docs/concepts/payment-types/payment-channels and channel_verify / channel_authorize method references https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/payment-channel-methods/ .

Claims are synthetic model checks of documented invariants: cumulative claim amount is monotonic, claim binds to channel ID, amount cannot exceed channel balance, expired channel cannot be claimed after expiration, settle delay governs close. Script prints full SHA-256 hashes. This is not a live network claim and uses no keys or funds.

Rerun: python3 check_channel.py
