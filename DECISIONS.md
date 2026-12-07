# Decisions

## D001 — Define Scope and research question (02 Nov 2026)
**Decided:** narrowed the scope to drop the 10 GbE network front end;
research question focuses on accuracy vs latency vs logic as bit-width falls
**Why:** Time limitations
**Alternatives rejected:** 


## D002 - Define project main goals (02 Nov 2026)
**Decided** Goal 1 (order book) is the core; Goals 2-3 depend on it

## D003 -
**Decided** Post-training quantisation as the main method; quantisation-aware training optional 

## D004 - Logistic regression fallback plan (5 Nov 2026)
**Decided** Logistic regression in RTL before the neural network, as stepping stone 
**why** Necessary to define stepping stone of success in project, and still have the logistic regression to show in case i run out of timre

## D005 - Ethernet deffereed to stretch goal(13 Nov 2026)
**Decided** Ethernet moverd from mainn project scope to  a stretch goal if main implemnetation created

## D006 -  Independent Golden Model and Bit-Exact Verification (18 Nov 2026)
**Decided** Python golden model and RTL will use different internal architecture, but top five bid/ask prices and quantities must match bit-for-bit after every ITCH message.
**why** Reduces common-mode bugs, where same incorrect interpretation or implementation is replicates in both models
**Alternatives rejected** Mirroring RTL architecture in python using fixed-size arrays
rejected because independent implentations provide greater verification confidence.
## D007 - sample day chosen (4 Dec 2026)
**Decided** Sample day 20 Jan 2020, Lobin uses this sample day so allows for some level of comparison


## D008 — Multiple stocks or one (06 Dec 2026)
**Decided:** My order book will track multiple stocks rather than one.
**Why:** More comparable to an actual order book, hence able to understand the impacts of a neural network more.
**Alternatives rejected:** 
**Open:**
- Which stocks? Not sure.
- Python and RTL both multi-stock, or Python only?
- Neural network: one model per stock, or one shared model? (Goal 2)