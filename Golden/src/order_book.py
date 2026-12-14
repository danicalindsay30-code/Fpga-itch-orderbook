
from dataclasses import dataclass, field


@dataclass
class OrderBook:
    orders: dict = field(default_factory=dict)
    seen_order_ids: set = field(default_factory=set)
    levels: dict = field(default_factory=dict)

    def top_n(self, stock_locate, side, n=10):

        prices = self.levels.get(stock_locate, {}).get(side, {})

        reverse = (side == "B")

        return sorted(prices.items(), reverse=reverse)[:n]

    # Update aggregated price levels
    def change_level(self, stock_locate, side, price, amount):

        stock_levels = self.levels.setdefault(stock_locate, {})
        side_levels = stock_levels.setdefault(side, {})

        new_total = side_levels.get(price, 0) + amount

        if new_total < 0:
            raise ValueError("Price level cannot have negative quantity.")

        if new_total == 0:
            side_levels.pop(price, None)
        else:
            side_levels[price] = new_total

        # Remove empty side and stock dictionaries
        if not side_levels:
            stock_levels.pop(side)

        if not stock_levels:
            self.levels.pop(stock_locate)

    # Add a new order
    def add_order(self, order):

        if order.id in self.seen_order_ids:
            raise ValueError("Order ID is already in use.")

        if order.shares <= 0:
            raise ValueError("Order shares must be positive.")

        self.orders[order.id] = order
        self.seen_order_ids.add(order.id)

        self.change_level(
            order.stock_locate,
            order.side,
            order.price,
            order.shares
        )

    # Retrieve an order
    def get_order(self, order_id):

        if order_id not in self.orders:
            raise ValueError("Order ID is not recognised.")

        return self.orders[order_id]

    # Remove an order entirely
    def remove_order(self, order_id):

        order = self.get_order(order_id)

        self.change_level(
            order.stock_locate,
            order.side,
            order.price,
            -order.shares
        )

        return self.orders.pop(order_id)

    # Reduce an order by a specified quantity
    def reduce_order(self, order_id, n):

        order = self.get_order(order_id)

        if n <= 0:
            raise ValueError("Reduction must be positive.")

        if n > order.shares:
            raise ValueError(
                "Cannot reduce by more shares than the order contains."
            )

        self.change_level(
            order.stock_locate,
            order.side,
            order.price,
            -n
        )

        order.shares -= n

        if order.shares == 0:
            self.orders.pop(order_id)

    # Number of currently live orders
    def get_order_count(self):
        return len(self.orders)


@dataclass
class Order:
    id: int
    stock_locate: int
    side: str
    price: int
    shares: int

    def is_empty(self):
        return self.shares == 0
