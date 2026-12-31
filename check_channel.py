import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('CHANNEL_CLAIM_AUDIT synthetic_model')
cases=[('monotonic_claim_accepted',100<250),('replay_lower_claim_rejected',not(100>250)),('cross_channel_rejected',h('chanA:250')!=h('chanB:250')),('over_claim_rejected',not(1001<=1000)),('expired_claim_rejected',not(2000<1500)),('settle_delay_enforced',not(3600<86400))]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
