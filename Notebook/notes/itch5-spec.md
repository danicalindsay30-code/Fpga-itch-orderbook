# Nasdaq TotalView-ITCH 5.0: my notes

**Source:** Nasdaq, *TotalView-ITCH 5.0* interface specification, rev. Apr 2023 (PDF not committed). File framing: Nasdaq *BinaryFILE* specification, v1.0.
**Read:** 18 Nov 2026
**Role in my project:** the protocol my golden model and RTL decoder implement.

> Page numbers are the "PAGE n" footers in the ITCH PDF. Offsets and lengths are in bytes, counted from the first byte of the message (the length prefix is not included).

---

## 1. Data types (Data Types section, p. 4)
| Type | How it is stored | Example / my note |
|---|---|---|
| Integer | Big-endian binary, **unsigned** unless stated otherwise | Lengths used: 1, 2, 4, 6, 8 bytes |
| Alpha | ASCII text, left-justified, padded on the right with spaces | e.g. stock `"AAPL    "` (8 bytes) |
| Price (4) | 4-byte big-endian integer with 4 implied decimal places | $10.00 → 100000 (0x000186A0). **Max 200,000.0000 = 2,000,000,000 = 0x77359400, which fits in 32 bits unsigned (even 31)**, so my RTL price width can be 32 bits |
| Price (8) | 8-byte integer with 8 implied decimal places | Only in the MWCB Decline Level message (V); not needed for the book |
| Timestamp | **6-byte** big-endian integer | Nanoseconds since midnight. 6 bytes has no Python `struct` code → use `int.from_bytes(b, "big")` |

**Big-endian:** the most significant byte is stored first, at the lowest address. Example: the 2-byte value 0x1234 is stored as `12 34`.

---

## 2. File framing (BinaryFILE spec, §1.1–1.2, p. 2)
- **Before each message in the file:** a 2-byte big-endian number giving the length N of the message (the "payload") that follows.
- **To read one message, my reader must:**
  1. Read 2 bytes → N (big-endian).
  2. If N = 0 → end of session: stop.
  3. Otherwise read the next N bytes = exactly one ITCH message → pass to the decoder.
  4. Repeat.
- **End of file:** a zero-length message marks the end of the session. If the file ends without one, it is **incomplete** → my reader should report it.
- **Independent check for later:** every message's N must equal the fixed total length for its type (first byte of the payload), from the tables below. E.g. every "A" must have N = 36. A mismatch means my table or my reader is wrong.
- **Live feed vs file:** the live feed wraps the same messages in SoupBinTCP or MoldUDP64 (Architecture, p. 3). The sample files use BinaryFILE instead.

---

## 3. Common header: the first fields of every message (p. 4)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| Message Type | 0 | 1 | Alpha | One letter saying which message this is ("A", "D", …) |
| Stock Locate | 1 | 2 | Integer | Which stock the message is about. Always 0 for S (system events cover the whole market) |
| Tracking Number | 3 | 2 | Integer | Nasdaq's internal counter: I can ignore it |
| Timestamp | 5 | 6 | Integer | Nanoseconds since midnight |

**Header total: 11 bytes** (the first message-specific field starts at offset 11). Checked: identical in S, R, A, E, X, D and U.

**Stock Locate (my words):** a small integer Nasdaq assigns to each stock for the day, starting at 1, meant to be used directly as an array index (Architecture, p. 3). It never changes during a day but **can differ between days**, so I must look it up from the R messages every day.

---

## 3.5 S system event
| Field           | Offset | Length | Type    | Notes                       |
|-----------------|--------|--------|---------|-----------------------------|
| Message Type    | 0      | 1      | Alpha   | `"S"`                       |
| Stock Locate    | 1      | 2      | Integer | Always 0 (market-wide)      |
| Tracking Number | 3      | 2      | Integer |                             |
| Timestamp       | 5      | 6      | Integer | ns since midnight           |
| Event Code      | 11     | 1      | Alpha   | O, S, Q, M, E, C            |

## 4. Stock Directory, type R (§1.2.1, pp. 5–8): only the fields I need
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| Stock Locate | 1 | 2 | Integer | The locate code for this stock today |
| Stock | 11 | 8 | Alpha | The ticker symbol, right-padded with spaces |

Total length of R: 39 bytes (last field, Inverse Indicator, is at offset 38, length 1). The other fields (market category, round lot size, ETP flags…) aren't needed for the book.

**How I'll find my stock's locate number:** R messages are sent at the start of the day for every active stock. Read them, find the one whose Stock field (with trailing spaces removed) equals my ticker, and store its Stock Locate. Then keep only messages whose bytes 1–2 equal that number.

---

## 5. Add Order: A (§1.3.1, p. 13) and F (§1.3.2, p. 13)
**Meaning (§1.3, p. 12):** a new order was accepted and added to the **displayable** book. Each has a day-unique Order Reference Number.

### A: Add Order, no MPID attribution
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| Message Type | 0 | 1 | Alpha | "A" |
| Stock Locate | 1 | 2 | Integer | |
| Tracking Number | 3 | 2 | Integer | |
| Timestamp | 5 | 6 | Integer | |
| Order Reference Number | 11 | 8 | Integer | Unique for the day: the key for my order table |
| Buy/Sell Indicator | 19 | 1 | Alpha | "B" = buy, "S" = sell |
| Shares | 20 | 4 | Integer | Number of shares in the order |
| Stock | 24 | 8 | Alpha | Ticker, right-padded with spaces |
| Price | 32 | 4 | Price (4) | Display price |

**Total length: 36 bytes**

### F: difference from A
- Extra field: **Attribution**, offset 36, length 4, Alpha (the market participant's ID, "MPID").
- Total length: **40 bytes**
- For my order book, F is treated **exactly like A**. The attribution doesn't affect the book.

---

## 6. Modify Order messages (§1.4, pp. 14–16)
**Key rule (§1.4 intro, p. 14, my words):** every modify message gives only the **Order Reference Number** of the original add, no price and no side. To get the current shares, subtract the modify's shares from the shares in the original add. Effects are cumulative across messages, and when an order's shares reach 0 it must be removed. → **This is why I need an order table.**

### E: Order Executed (§1.4.1, p. 14)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| (header) | 0–10 | 11 | | |
| Order Reference Number | 11 | 8 | Integer | Which order |
| Executed Shares | 19 | 4 | Integer | Shares traded |
| Match Number | 23 | 8 | Integer | Day-unique trade ID (not needed for the book) |

Total: **31 bytes** · Effect on the book: look up the order → subtract Executed Shares from it and from its price level. Remove the order if it reaches 0. An order can be executed in several parts.

### C: Order Executed With Price (§1.4.2, pp. 14–15)
Difference from E: adds **Printable** (offset 31, 1, Alpha) and **Execution Price** (offset 32, 4, Price (4)). Used when the order traded at a price different from its displayed price · Total: **36 bytes** · Effect on the book: **same as E**. Shares come off the order's **resting** price level (from the order table), not the execution price.
Printable flag: "Y" = printable, "N" = non-printable, meaning the shares will be counted in a later bulk print (e.g. a cross). It matters for trade volume statistics, **not for the book**: the shares still leave the book either way.

### X: Order Cancel (§1.4.3, p. 15)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| (header) | 0–10 | 11 | | |
| Order Reference Number | 11 | 8 | Integer | Which order |
| Cancelled Shares | 19 | 4 | Integer | Shares removed |

Total: **23 bytes** · Effect on the book: **partial** cancel. Subtract Cancelled Shares from the order and its price level (remove the order if it reaches 0).

### D: Order Delete (§1.4.4, p. 15)
Fields after the header: Order Reference Number (offset 11, 8, Integer) only · Total: **19 bytes** · Effect on the book: remove the order completely. Subtract **all its remaining shares** (from the order table) from its price level.

### U: Order Replace (§1.4.5, pp. 15–16)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| (header) | 0–10 | 11 | | |
| Original Order Reference Number | 11 | 8 | Integer | Order being replaced |
| New Order Reference Number | 19 | 8 | Integer | Used from now on |
| Shares | 27 | 4 | Integer | New total displayed quantity |
| Price | 31 | 4 | Price (4) | New display price |

Total: **35 bytes**
- **Old reference number:** all its remaining shares are removed, and it is never used again (like a D).
- **New reference number:** a new order is added with the new shares and price (like an A).
- **Queue priority:** the spec treats it as remove-and-add with a new reference, so the order effectively re-enters the book *(the spec doesn't spell out priority here; check the Nasdaq FAQ)*. My book stores only a **total per price level**, so priority doesn't affect my output.
- **Side and stock are not included** (they can't change). Take them from the original order in my order table ("Firms should retain the side, stock symbol and MPID from the original Add Order message", p. 16).

---

## 7. Trade messages: P, Q, B (§1.5, pp. 16–18, skim)
- **P (non-cross trade, 44 bytes)** reports executions of **non-displayed (hidden)** orders, which never had an Add Order message. It **does not** change the visible book: the spec says firms "just looking to build and track the Nasdaq execution system display" may ignore it (p. 16). It could be useful later as a trade-flow feature.
- **Q (cross trade, 40 bytes):** the bulk result of the opening, closing and other crosses (auctions). **B (broken trade, 19 bytes):** a past execution was cancelled as erroneous. The spec says B has no impact on the current book (p. 18). **I don't need them for the book.**

**Messages my book uses:** R (find locate), A, F, E, C, X, D, U. **Plus S** for start/end of market hours (Q at 9:30, M at 16:00) and end of messages (C).

---

## 8. One order's life (draw it)
A or F (add) → any number of E / C (partial executions) and X (partial cancels) → ends by: shares reach 0 via E/C/X, **or** D (delete), **or** U (replaced → the old reference ends and a new order begins with the new reference).
Sketch: [figures/order-lifecycle.png](../figures/order-lifecycle.png)

---

## 9. Check: decode one message by hand
A made-up A message: buy 100 shares of AAPL at $10.00, order reference 101, at 9:30:00.000 (34,200,000,000,000 ns), stock locate 13 (made up).

```
offset  bytes                     field
-       00 24                     BinaryFILE length prefix = 36 (not part of the message)
0       41                        Message Type = "A"
1       00 0D                     Stock Locate = 13
3       00 00                     Tracking Number = 0
5       1F 1A CE D9 F0 00         Timestamp = 34,200,000,000,000 ns (09:30:00)
11      00 00 00 00 00 00 00 65   Order Reference Number = 101
19      42                        Buy/Sell = "B"
20      00 00 00 64               Shares = 100
24      41 41 50 4C 20 20 20 20   Stock = "AAPL    "
32      00 01 86 A0               Price = 100000 → $10.0000
```
Total: 36 bytes ✓ 

---

## 10. Open questions
- [ ] Which stock should I use? (Liquid enough for a rich dataset, but not so busy that the order table gets huge. Check message counts per stock for my sample day.)
- [ ] U and queue priority: confirm in the Nasdaq ITCH FAQ (doesn't affect a per-level book).
- [ ] Dataset: keep only messages between S-message codes Q (9:30) and M (16:00)? The book must still process the whole day.
- [ ] How big must the RTL order table be? Count the maximum number of live orders for my stock during the day.
- [ ] Price window for the fixed-tick book: how far do prices move from the opening price during the day?
