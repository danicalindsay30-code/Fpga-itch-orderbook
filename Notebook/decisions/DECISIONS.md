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

## DOO10 - Reader is a genrator function 
**why** Remembers nothing in between messages
**alternatives rejected** A class with methods 

## D0011 - End marker optional 

**why** The spec said file ends with 00 00; but the real sample file 
ends with S/C and no marker hence added optional end marker as a varible to file checker function 
**Alternatives rejected** Just accept end at system message but could falsely pass
other sample days

## D0012 - Repeated R messages Handling
**why** Repeated R message is okay as long as they have the same ticker

## D0013 - Stock selection 
**why** stock selection will be based on full day message counts, to determine the usage fo stocks and the impacts of which ones for the regression model 

## D0014 - Stock selection for the order-Book Dataset(8 Dec 2026)
**Decided** Track three stocks in the python Golden model: QQQ, AMD and FANG
- QQQ - selected as ETF provides comparison with an individual company's order flow
- AMD - selected as a high activity individual stock
- FANG -selected  to enable direct comparison with LOBIN paper

**Why** The three provide different evaluation purposes. an ETF, a high activity individual company, and a stock used in an existing FPGA/ in-network limit order book study. 

**Alternatives Rejected**  Tracking one stock in python wasnt chosen as it limits the ability to invesitigate differences in order-flow behaviour

## D0015 decison on # of stocks in RTL 

## D0016 Repeated R for requested stock
**Decided** if stock locate ID matches the original, accept it and yield the message,
if stock locate ID differ, raise error, do not overwrite the original stock locate id 

## D0017 
**why** the decoder handles R,S,A,F,E,C,X,D,U; every other type is counted and skipped 
none of the other change the visible book; keepuing scope tight before the interim
**revisit** H (halts) and I/P (possible features) when building the goal 2 dataset.

## D0018 - Price-Level Structure for the Golden Model(14 Dec 2026)

**Decided** Use a dictionary per side (bids and asks), mapping each price to its total shares. Update quantities on each event and remove price levels when their quantity reaches zero. Sort prices to retrieve the top N levels.

**Why** Simple to implement, easy to debug and prioritises correctness over performance.

**Alternatives Rejected** Recomputing totals after every message is inefficient, while maintaining an always-sorted structure adds unnecessary complexity.

## D0019 - Top-N Order Book Depth (14 Dec 2026)

**Decided** Track the top 10 bid and ask price levels per stock.

**Why** Provides sufficient order-book depth for the neural network and aligns with the LOBIN paper for comparison.

**Alternatives Rejected** 5 levels was rejected to retain more order-book depth.

## D0020 - Golden Model Snapshot Output (14 Dec 2026)

**Decided** Use CSV, writing one snapshot after every book-changing message for the selected stocks (QQQ, AMD and FANG). Each row records the stock ticker, message index, timestamp and top 10 bid and ask price levels with their quantities.

**Why** CSV is compact, easy to inspect and loads directly into pandas for analysis and comparison against RTL outputs.

**Alternatives Rejected** JSON Lines was rejected because CSV is simpler for large datasets and numerical analysis.