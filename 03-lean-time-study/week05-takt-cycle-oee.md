# Week 5: takt time, cycle time and OEE

My practice after the lesson. Write every sum out (like `420 / 240 = 1.75`), not just the answer.

## Cheat sheet

| Term | Formula | Question it answers |
| --- | --- | --- |
| Available time | shift − planned breaks | How much time can we actually work? |
| Takt time | available time ÷ customer demand | How often must one unit be finished to keep up with customers? |
| Cycle time | measured with a stopwatch | How often does one unit actually come off this step? |
| Line cycle time | the slowest step (the bottleneck) | How often does one unit come off the whole line? |
| Availability | run time ÷ planned production time | Of the time it should run, how much did it run? |
| Performance | (ideal cycle time × total count) ÷ run time | While running, how close to full speed? |
| Quality | good count ÷ total count | Of what it made, how much was good? |
| OEE | availability × performance × quality | Of the time it should run, how much made good units at full speed? |

## Part 1: takt time (a falafel stand)

A falafel stand is open 7:00 to 15:00. Staff take a 30-minute lunch and two 15-minute breaks, and the stand closes during breaks. Customers buy 240 sandwiches a day.

1. Available time:480-30-15-15=420
2. Takt time, in minutes and in seconds:420/240=1.75 minutes so 1 minute and 45 seconds
3. On Fridays customers buy 300. Takt time on Fridays:420/300=1.4 minutes so 1 minute and 24 seconds
4. Did takt get longer or shorter on Friday? In one sentence, what does that mean for the staff?
takt got shorter on Friday, the staff has to work faster if they want to keep up with the amount of customers
## Part 2: cycle time against takt (same stand, a normal day)

A stopwatch study gives these cycle times per sandwich:

| Step                       | Cycle time |
| -------------------------- | ---------- |
| Take the order and payment | 1.2 min    |
| Fry the falafel            | 1.5 min    |
| Assemble the sandwich      | 2.0 min    |
| Wrap and hand over         | 0.6 min    |

5. Which step can't keep up with the takt time from question 2, and why? assembling the sandwich: it takes 2.0 minutes but the takt time is 1.75 minutes, so it falls 0.25 minutes behind on every sandwich
6. What is the line's cycle time? 2.0 minutes. All four steps work at the same time on different sandwiches, so a sandwich comes out every time the slowest step (assembly) finishes. 1.2 + 1.5 + 2.0 + 0.6 = 5.3 minutes is the work on one sandwich, not how often one comes out
7. How many sandwiches can the stand make in the available time from question 1? How many customers go without? 420 / 2.0 = 210 sandwiches. 240 - 210 = 30 customers go without
8. Give two different ways to fix it (not "work faster"). add a second person on assembly, so two sandwiches are assembled at once (2.0 / 2 = 1.0 minutes each), or move part of the assembly (like adding the sauce and salad) to the order taker, who has spare time on every sandwich. speeding up frying or ordering wouldn't help because they already keep up
9. The order step finishes 0.55 min before takt every sandwich. Which of the 8 wastes is that, and is it a problem? its waiting, but on its own it's not a big problem: some idle time at a step that isn't the bottleneck is normal, and that spare time is where part of the assembly work can go (question 8)

## Part 3: OEE (a juice bottling machine)

One shift on a bottling machine:

- Shift: 8 hours, with a 30-minute planned lunch when the machine is off
- Breakdown: 40 minutes
- Changeover from orange to mango: 20 minutes
- Ideal cycle time: 0.5 min per bottle
- Bottles made: 702, of which 27 were rejected

10. Planned production time:480-30=450
11. Run time: 450 - 40 - 20 = 390 (the breakdown and the changeover both stop the machine)
12. Availability: 390 / 450 = 86.7%
13. Performance: (0.5 x 702) / 390 = 351 / 390 = 90%
14. Quality: 702 - 27 = 675 good bottles, 675 / 702 = 96.2%
15. OEE: 0.867 x 0.90 x 0.962 = 75.0%
16. Check it the short way: (ideal cycle time × good count) ÷ planned production time =0.5 x 675/450=75%
17. Which of the three factors is worst? Name the 8-wastes type behind it and one idea to improve it. 
Availability is the worst (86.7%). The waste behind it is waiting: the machine stood still for 60 minutes, 40 for the breakdown and 20 for the changeover. To improve it, have engineers ready to service the machine the second it breaks down, or better, maintain it on a schedule so it doesn't break down in the first place (preventive maintenance).
18. Why isn't the 30-minute lunch counted as lost availability?
because the 30 minutes of lunch are planned not something unexpected

## Part 4: explain it back

19. The difference between takt time and cycle time, in one sentence:
takt time is the time it takes to keep up with the customers demand in the available time, but the cycle time is the time it actually takes to finish 1 unit or product 
20. Why OEE multiplies the three factors instead of averaging them:
because they arent independent losses they compound sequentially on the same production capacity. 
