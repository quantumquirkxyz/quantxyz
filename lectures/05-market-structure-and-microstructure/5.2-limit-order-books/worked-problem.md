# Worked problem 5.2: partial depth consumption

Buy Q=7 units from asks (100,2), (101,3), (103,5), where each pair is
(price,size).

1. Consume x1=min(2,7)=2; remaining quantity is 7-2=5.
2. Consume x2=min(3,5)=3; remaining quantity is 5-3=2.
3. Consume x3=min(5,2)=2; remaining quantity is 2-2=0.
4. Notional is 2(100)+3(101)+2(103)=709.
5. VWAP is 709/7=101.285714... USD/unit.

The best ask alone understates the average execution price because the order
walks three levels.
