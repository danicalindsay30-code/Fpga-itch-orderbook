# Nasdaq TotalView-ITCH 5.0: my notes

**Source:** Nasdaq, *TotalView-ITCH 5.0* interface specification, rev. Apr 2023 (PDF not committed). File framing: Nasdaq *BinaryFILE* specification.
**Read:** __ Nov 2026
**Role in my project:** the protocol my golden model and RTL decoder implement.

> Fill every `__` from the spec yourself, with the page number. Write notes in your own words.

---

## 1. Data types (Data Types section, p. __)
| Type | How it is stored | Example / my note |
|---|---|---|
| Integer | | Byte order: __ (big- or little-endian?) |
| Alpha | | Padding: __ |
| Price (4) | | $10.00 is stored as __ |
| Price (8) | | Used in which messages? __ |
| Timestamp | __ bytes, meaning: __ | |

**In my own words, big-endian means:** __

---

## 2. File framing (BinaryFILE spec, p. __)
- Before each message in the file there is: __
- So to read one message, my reader must: __
- **Independent check for later:** every message of type X in the file should have length __ (from the tables below).

---

## 3. Common header: the first fields of every message (p. __)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |

Header total: __ bytes
**Stock Locate (my words):** __

---

## 4. Stock Directory, type R (§1.2.1, p. __), only the fields I need
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |
| | | | | |

**How I'll find my stock's locate number:** __

---

## 5. Add Order: A (§1.3.1, p. __) and F (§1.3.2, p. __)
### A: Add Order, no MPID attribution
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |

Total length: __ bytes

### F: difference from A
- Extra field(s): __
- Total length: __ bytes
- For my order book, F is treated: __

---

## 6. Modify Order messages (§1.4, p. __)
**Key rule (§1.4 intro, my words):** __

### E: Order Executed (p. __)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |

Total: __ bytes · Effect on the book: __

### C: Order Executed With Price (p. __)
Difference from E: __ · Total: __ bytes · Effect on the book: __
Printable flag: what it means and whether it matters for the book: __

### X: Order Cancel (p. __)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |

Total: __ bytes · Effect on the book: __

### D: Order Delete (p. __)
Fields after the header: __ · Total: __ bytes · Effect on the book: __

### U: Order Replace (p. __)
| Field | Offset | Length | Type | Notes |
|---|---|---|---|---|
| | | | | |

Total: __ bytes
- What happens to the **old** reference number: __
- What happens to the order's **queue priority**: __
- Is the side included? If not, where do I get it: __

---

## 7. Trade messages: P, Q, B (§1.5, skim)
- P (non-cross trade) reports: __. It **does / does not** change the visible book because: __
- Q and B: __. Do I need them? __

---

## 8. One order's life (draw it)
A (add) → … → D (delete). Draw every path an order can take through E, C, X, D and U.
Sketch: [figures/order-lifecycle.png](../figures/order-lifecycle.png)

---

## 9. Check: decode one message by hand
Make up an A message (ref 101, buy 100 shares of a stock at $10.00). Write its bytes in hex, field by field, using the table in section 5.

```
offset  bytes        field
0       __           __
...
```

---

## 10. Open questions
- [ ] __
- [ ] __
