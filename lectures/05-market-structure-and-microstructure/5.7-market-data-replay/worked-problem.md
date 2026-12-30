# Worked problem 5.7: gap recovery

Start with snapshot sequence 10. The next delta has sequence 12, so expected
sequence 11 is missing.

1. Record a gap ((11,12)).
2. Do not apply delta 12 under the recovery policy.
3. Reject delta 13 while awaiting a snapshot.
4. Apply a new snapshot at sequence 20.
5. Resume only with delta 21.

This preserves an auditable boundary between known and unknown book state.
Continuing with delta 12 would produce plausible-looking but unverified
levels, which is more dangerous than an explicit missing-data failure.
