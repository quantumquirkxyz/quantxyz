# Worked problem 5.3: signed flow and OFI

The trade batch is buy (2), sell (1), buy (3) units.

1. Buy volume (=2+3=5); sell volume (=1).
2. Signed volume (=5-1=4) units.
3. Total volume (=5+1=6) units.
4. Imbalance (I_V=4/6=2/3\approx0.6667).

For quotes changing from ((b,q_b,a,q_a)=(99,2,101,4)) to
((100,3,101,5)), bid improvement contributes (+3), unchanged ask
contributes (-(5-4)=-1), so top-level OFI is (3-1=2) units.
