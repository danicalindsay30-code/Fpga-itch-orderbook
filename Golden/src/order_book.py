
from dataclasses import dataclass, field
from src import events


@dataclass
class OrderBook:
    orders: dict = field(default_factory=dict)
    seen_order_ids: set = field(default_factory=set)
    levels: dict = field(default_factory=dict)

    # TOP-N PRICE LEVELS


    def top_n(self, stock_locate, side, n=10):

        prices = self.levels.get(stock_locate, {}).get(side, {})

        reverse = (side == "B")

        return sorted(prices.items(), reverse=reverse)[:n]


    # UPDATE PRICE LEVELS

    def change_level(self, stock_locate, side, price, amount):

        stock_levels = self.levels.get(stock_locate, {})
        side_levels = stock_levels.get(side, {})

        new_total = side_levels.get(price, 0) + amount

        if new_total < 0:
            raise ValueError("Price level cannot have negative quantity.")

        if new_total == 0:
            side_levels.pop(price, None)
        else:
            stock_levels = self.levels.setdefault(stock_locate, {})
            side_levels = stock_levels.setdefault(side, {})
            side_levels[price] = new_total

        if stock_locate in self.levels:
            stock_levels = self.levels[stock_locate]

            if side in stock_levels and not stock_levels[side]:
                stock_levels.pop(side)

            if not stock_levels:
                self.levels.pop(stock_locate)


    # ADD ORDER
  

    def add_order(self, order):

        if order.id in self.seen_order_ids:
            raise ValueError("Order ID is already in use.")

        if order.shares <= 0:
            raise ValueError("Order shares must be positive.")

        self.change_level(
            order.stock_locate,
            order.side,
            order.price,
            order.shares
        )

        self.orders[order.id] = order
        self.seen_order_ids.add(order.id)


    # GET ORDER

    def get_order(self, order_id):

        if order_id not in self.orders:
            raise ValueError("Order ID is not recognised.")

        return self.orders[order_id]
    # REMOVE ORDER

    def remove_order(self, order_id):

        order = self.get_order(order_id)

        self.change_level(
            order.stock_locate,
            order.side,
            order.price,
            -order.shares
        )

        return self.orders.pop(order_id)

    # REDUCE ORDER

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

    # ORDER COUNT

    def get_order_count(self):
        return len(self.orders)

    # APPLY DECODED ITCH EVENT

    def apply(self, event):

        # A / F: Add Order

        if isinstance(event, (events.AddOrder, events.AddOrderMPID)):

            order = Order(
                id=event.order_ref,
                stock_locate=event.stock_locate,
                side=event.side,
                price=event.price,
                shares=event.shares
            )

            self.add_order(order)

        # E / C / X: Reduce Order

        elif isinstance(event, (
            events.OrderExecuted,
            events.OrderExecutedPrice,
            events.OrderCancel
        )):

            order = self.get_order(event.order_ref)

            if event.stock_locate != order.stock_locate:
                raise ValueError("Stock Locate mismatch.")

            if isinstance(event, events.OrderCancel):
                amount = event.cancelled_shares
            else:
                amount = event.executed_shares

            self.reduce_order(event.order_ref, amount)

        # D: Delete Order

        elif isinstance(event, events.OrderDelete):

            order = self.get_order(event.order_ref)

            if event.stock_locate != order.stock_locate:
                raise ValueError("Stock Locate mismatch.")

            self.remove_order(event.order_ref)

        # U: Replace Order

        elif isinstance(event, events.OrderReplace):

            old = self.get_order(event.order_ref)

            if event.stock_locate != old.stock_locate:
                raise ValueError("Stock Locate mismatch.")

            if event.new_ref in self.seen_order_ids:
                raise ValueError("New Order ID is already in use.")

            if event.shares <= 0:
                raise ValueError("Order shares must be positive.")

            self.remove_order(event.order_ref)

            new_order = Order(
                id=event.new_ref,
                stock_locate=old.stock_locate,
                side=old.side,
                price=event.price,
                shares=event.shares
            )

            self.add_order(new_order)

        else:
            raise ValueError(
                f"Unsupported event type: {type(event).__name__}"
            )

# ORDER DATACLASS

@dataclass
class Order:
    id: int
    stock_locate: int
    side: str
    price: int
    shares: int
