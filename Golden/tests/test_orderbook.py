
import pytest

from src.order_book import OrderBook, Order
from src import events

# EVENT CONSTRUCTION HELPERS

def header(stock_locate=100):
    return {
        "stock_locate": stock_locate,
        "tracking_number": 1,
        "timestamp": 1000
    }


def make_add(order_ref=1, side="B", shares=100,
             price=10000, stock_locate=100):

    return events.AddOrder(
        **header(stock_locate),
        order_ref=order_ref,
        side=side,
        shares=shares,
        stock="AMD",
        price=price
    )


def make_execute(order_ref=1, shares=20, stock_locate=100):

    return events.OrderExecuted(
        **header(stock_locate),
        order_ref=order_ref,
        executed_shares=shares,
        matched_num=1
    )


def make_cancel(order_ref=1, shares=20, stock_locate=100):

    return events.OrderCancel(
        **header(stock_locate),
        order_ref=order_ref,
        cancelled_shares=shares
    )


def make_delete(order_ref=1, stock_locate=100):

    return events.OrderDelete(
        **header(stock_locate),
        order_ref=order_ref
    )


def make_replace(order_ref=1, new_ref=2, shares=60,
                 price=10100, stock_locate=100):

    return events.OrderReplace(
        **header(stock_locate),
        order_ref=order_ref,
        new_ref=new_ref,
        shares=shares,
        price=price
    )



# 1. BASIC ORDER MANAGEMENT


def test_add_order():

    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)

    assert book.orders[1] == order
    assert book.levels[100]["B"][10000] == 50
    assert 1 in book.seen_order_ids


def test_add_duplicate_order_id():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="already in use"):
        book.add_order(Order(1, 100, "B", 10100, 30))


def test_cannot_reuse_deleted_order_id():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.remove_order(1)

    with pytest.raises(ValueError, match="already in use"):
        book.add_order(Order(1, 100, "B", 10000, 50))


def test_add_zero_shares():

    book = OrderBook()

    with pytest.raises(ValueError):
        book.add_order(Order(1, 100, "B", 10000, 0))


def test_get_order():

    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)

    assert book.get_order(1) == order


def test_get_unknown_order():

    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.get_order(999)



# 2. REMOVE ORDER


def test_remove_order():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    removed = book.remove_order(1)

    assert removed.shares == 50
    assert 1 not in book.orders
    assert 100 not in book.levels


def test_remove_unknown_order():

    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.remove_order(999)

# 3. REDUCE ORDER

def test_reduce_order():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 100))
    book.reduce_order(1, 30)

    assert book.orders[1].shares == 70
    assert book.levels[100]["B"][10000] == 70


def test_reduce_order_to_zero():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 100))
    book.reduce_order(1, 100)

    assert 1 not in book.orders
    assert 100 not in book.levels


def test_reduce_too_many_shares():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="more shares"):
        book.reduce_order(1, 60)

    assert book.orders[1].shares == 50
    assert book.levels[100]["B"][10000] == 50


def test_reduce_zero_shares():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="positive"):
        book.reduce_order(1, 0)


def test_reduce_negative_shares():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="positive"):
        book.reduce_order(1, -10)


def test_reduce_unknown_order():

    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.reduce_order(999, 10)


# 4. PRICE-LEVEL AGGREGATION

def test_price_level_aggregation():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10000, 30))

    assert book.levels[100]["B"][10000] == 80

    book.remove_order(1)

    assert book.levels[100]["B"][10000] == 30

    book.remove_order(2)

    assert 100 not in book.levels


def test_different_prices():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10100, 30))

    assert book.levels[100]["B"] == {
        10000: 50,
        10100: 30
    }


def test_different_sides():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "S", 10000, 30))

    assert book.levels[100]["B"][10000] == 50
    assert book.levels[100]["S"][10000] == 30


def test_different_stocks():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 200, "B", 10000, 30))

    assert book.levels[100]["B"][10000] == 50
    assert book.levels[200]["B"][10000] == 30

# 5. TOP-N

def test_top_n_bids():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10200, 30))
    book.add_order(Order(3, 100, "B", 10100, 40))

    assert book.top_n(100, "B", 2) == [
        (10200, 30),
        (10100, 40)
    ]


def test_top_n_asks():

    book = OrderBook()

    book.add_order(Order(1, 100, "S", 10300, 50))
    book.add_order(Order(2, 100, "S", 10100, 30))
    book.add_order(Order(3, 100, "S", 10200, 40))

    assert book.top_n(100, "S", 2) == [
        (10100, 30),
        (10200, 40)
    ]


def test_top_n_missing_stock():

    book = OrderBook()

    assert book.top_n(999, "B") == []


def test_top_n_missing_side():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    assert book.top_n(100, "S") == []


# 6. ORDER COUNT

def test_order_count():

    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10100, 30))

    assert book.get_order_count() == 2

    book.remove_order(1)

    assert book.get_order_count() == 1

    book.reduce_order(2, 30)

    assert book.get_order_count() == 0

# 7. APPLY: ADD ORDER A / F

def test_apply_add_order_A():

    book = OrderBook()

    event = make_add(
        order_ref=1,
        side="B",
        shares=100,
        price=10000
    )

    book.apply(event)

    assert book.orders[1].shares == 100
    assert book.levels[100]["B"][10000] == 100


def test_apply_add_order_F():

    book = OrderBook()

    event = events.AddOrderMPID(
        **header(100),
        order_ref=1,
        side="S",
        shares=500,
        stock="AMD",
        price=251000,
        attribution="TEST"
    )

    book.apply(event)

    assert book.orders[1].side == "S"
    assert book.levels[100]["S"][251000] == 500

# 8. APPLY: EXECUTION E

def test_apply_execution_E():

    book = OrderBook()

    book.apply(make_add(shares=100))
    book.apply(make_execute(shares=30))

    assert book.orders[1].shares == 70
    assert book.levels[100]["B"][10000] == 70


# 9. APPLY: EXECUTION C

def test_apply_execution_C():

    book = OrderBook()

    book.apply(make_add(shares=100))

    event = events.OrderExecutedPrice(
        **header(100),
        order_ref=1,
        executed_shares=20,
        matched_num=1,
        printable="Y",
        execution_price=10000
    )

    book.apply(event)

    assert book.orders[1].shares == 80
    assert book.levels[100]["B"][10000] == 80


# 10. APPLY: CANCEL X

def test_apply_cancel_X():

    book = OrderBook()

    book.apply(make_add(shares=100))
    book.apply(make_cancel(shares=30))

    assert book.orders[1].shares == 70
    assert book.levels[100]["B"][10000] == 70


# 11. APPLY: DELETE D

def test_apply_delete_D():

    book = OrderBook()

    book.apply(make_add(shares=100))
    book.apply(make_delete())

    assert 1 not in book.orders
    assert 100 not in book.levels


# 12. EXERCISE 3: A -> E -> X -> D

def test_execution_cancel_delete_trace():

    book = OrderBook()

    # A: Sell 500 shares at 251000
    book.apply(make_add(
        order_ref=1,
        side="S",
        shares=500,
        price=251000
    ))

    assert book.levels[100]["S"][251000] == 500

    # E: Execute 120
    book.apply(make_execute(shares=120))

    assert book.levels[100]["S"][251000] == 380

    # X: Cancel 80
    book.apply(make_cancel(shares=80))

    assert book.levels[100]["S"][251000] == 300

    # D: Delete remaining 300
    book.apply(make_delete())

    assert 1 not in book.orders
    assert 100 not in book.levels

# 13. APPLY: REPLACE U

def test_apply_replace_U():

    book = OrderBook()

    # Original buy order: 100 @ 10000
    book.apply(make_add(
        order_ref=1,
        side="B",
        shares=100,
        price=10000
    ))

    # Replace with new reference: 60 @ 10100
    book.apply(make_replace(
        order_ref=1,
        new_ref=2,
        shares=60,
        price=10100
    ))

    assert 1 not in book.orders

    assert book.orders[2].shares == 60
    assert book.orders[2].side == "B"
    assert book.orders[2].stock_locate == 100
    assert book.orders[2].price == 10100

    assert 10000 not in book.levels.get(100, {}).get("B", {})

    assert book.levels[100]["B"][10100] == 60


# 14. STOCK LOCATE VALIDATION

def test_execution_stock_locate_mismatch():

    book = OrderBook()

    book.apply(make_add(shares=100))

    with pytest.raises(ValueError, match="Stock Locate mismatch"):
        book.apply(make_execute(shares=20, stock_locate=200))

    assert book.orders[1].shares == 100
    assert book.levels[100]["B"][10000] == 100


def test_cancel_stock_locate_mismatch():

    book = OrderBook()

    book.apply(make_add(shares=100))

    with pytest.raises(ValueError, match="Stock Locate mismatch"):
        book.apply(make_cancel(shares=20, stock_locate=200))

    assert book.orders[1].shares == 100


def test_delete_stock_locate_mismatch():

    book = OrderBook()

    book.apply(make_add(shares=100))

    with pytest.raises(ValueError, match="Stock Locate mismatch"):
        book.apply(make_delete(stock_locate=200))

    assert 1 in book.orders


def test_replace_stock_locate_mismatch():

    book = OrderBook()

    book.apply(make_add(shares=100))

    with pytest.raises(ValueError, match="Stock Locate mismatch"):
        book.apply(make_replace(stock_locate=200))

    assert 1 in book.orders
    assert book.orders[1].shares == 100


# 15. INVALID EVENTS

def test_replace_duplicate_new_reference():

    book = OrderBook()

    book.apply(make_add(order_ref=1, shares=100))
    book.apply(make_add(order_ref=2, shares=50))

    with pytest.raises(ValueError, match="already in use"):
        book.apply(make_replace(order_ref=1, new_ref=2))

    # Original order must remain unchanged
    assert book.orders[1].shares == 100
    assert book.orders[2].shares == 50


def test_apply_unknown_order():

    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.apply(make_execute(order_ref=999))


def test_apply_unsupported_event():

    book = OrderBook()

    with pytest.raises(ValueError, match="Unsupported event type"):
        book.apply(object())
