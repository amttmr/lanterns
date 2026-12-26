facts = {"LOAN": {"due21", "one_renewal_unless_hold"}}
draft = [("due21", "LOAN"), ("always_renew", "LOAN")]
unsupported = [claim for claim, ref in draft
               if claim not in facts.get(ref, set())]
print(unsupported)
