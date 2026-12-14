
import pytest

from src.order_book import OrderBook, Order


# --------------------------------------------------
# 1. ADD ORDER
# --------------------------------------------------

def test_add_order():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)

    assert book.orders[1] == order
    assert 1 in book.seen_order_ids
    assert book.levels[100]["B"][10000] == 50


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


def test_add_order_with_zero_shares():
    book = OrderBook()

    with pytest.raises(ValueError):
        book.add_order(Order(1, 100, "B", 10000, 0))


# --------------------------------------------------
# 2. GET ORDER
# --------------------------------------------------

def test_get_order():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)

    assert book.get_order(1) == order


def test_get_unknown_order():
    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.get_order(999)


# --------------------------------------------------
# 3. REMOVE ORDER
# --------------------------------------------------

def test_remove_order():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)
    removed = book.remove_order(1)

    assert removed == order
    assert 1 not in book.orders
    assert 100 not in book.levels


def test_remove_unknown_order():
    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.remove_order(999)


# --------------------------------------------------
# 4. REDUCE ORDER
# --------------------------------------------------

def test_reduce_order():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 100)

    book.add_order(order)
    book.reduce_order(1, 30)

    assert book.orders[1].shares == 70
    assert book.levels[100]["B"][10000] == 70


def test_reduce_order_to_zero():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 100)

    book.add_order(order)
    book.reduce_order(1, 100)

    assert 1 not in book.orders
    assert 100 not in book.levels


def test_reduce_order_by_too_many_shares():
    book = OrderBook()
    order = Order(1, 100, "B", 10000, 50)

    book.add_order(order)

    with pytest.raises(ValueError, match="more shares"):
        book.reduce_order(1, 60)

    assert book.orders[1].shares == 50
    assert book.levels[100]["B"][10000] == 50


def test_reduce_order_by_zero():
    book = OrderBook()
    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="positive"):
        book.reduce_order(1, 0)


def test_reduce_order_by_negative_shares():
    book = OrderBook()
    book.add_order(Order(1, 100, "B", 10000, 50))

    with pytest.raises(ValueError, match="positive"):
        book.reduce_order(1, -10)


def test_reduce_unknown_order():
    book = OrderBook()

    with pytest.raises(ValueError, match="not recognised"):
        book.reduce_order(999, 10)


# --------------------------------------------------
# 5. PRICE-LEVEL AGGREGATION
# --------------------------------------------------

def test_price_level_aggregation():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10000, 30))

    assert book.levels[100]["B"][10000] == 80

    book.remove_order(1)

    assert book.levels[100]["B"][10000] == 30

    book.remove_order(2)

    assert 100 not in book.levels
    assert book.get_order_count() == 0


def test_different_prices_have_separate_levels():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10100, 30))

    assert book.levels[100]["B"] == {
        10000: 50,
        10100: 30
    }


def test_different_sides_have_separate_levels():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "S", 10000, 30))

    assert book.levels[100]["B"][10000] == 50
    assert book.levels[100]["S"][10000] == 30


def test_different_stocks_have_separate_levels():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 200, "B", 10000, 30))

    assert book.levels[100]["B"][10000] == 50
    assert book.levels[200]["B"][10000] == 30


def test_price_level_removed_when_quantity_reaches_zero():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.remove_order(1)

    assert 100 not in book.levels


# --------------------------------------------------
# 6. TOP-N PRICE LEVELS
# --------------------------------------------------

def test_top_n_bids():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10200, 30))
    book.add_order(Order(3, 100, "B", 10100, 40))

    result = book.top_n(100, "B", 2)

    assert result == [
        (10200, 30),
        (10100, 40)
    ]


def test_top_n_asks():
    book = OrderBook()

    book.add_order(Order(1, 100, "S", 10300, 50))
    book.add_order(Order(2, 100, "S", 10100, 30))
    book.add_order(Order(3, 100, "S", 10200, 40))

    result = book.top_n(100, "S", 2)

    assert result == [
        (10100, 30),
        (10200, 40)
    ]


def test_top_n_missing_stock():
    book = OrderBook()

    assert book.top_n(999, "B", 5) == []


def test_top_n_missing_side():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))

    assert book.top_n(100, "S", 5) == []


# --------------------------------------------------
# 7. ORDER COUNT
# --------------------------------------------------

def test_order_count():
    book = OrderBook()

    book.add_order(Order(1, 100, "B", 10000, 50))
    book.add_order(Order(2, 100, "B", 10100, 30))

    assert book.get_order_count() == 2

    book.remove_order(1)

    assert book.get_order_count() == 1

    book.reduce_order(2, 30)

    assert book.get_order_count() == 0
