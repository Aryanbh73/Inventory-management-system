
import unittest


def calculate_inventory_value(products):
    return sum(
        product["current_stock"] * product["purchase_price"]
        for product in products
    )


def calculate_reorder_quantity(
    forecast_demand,
    safety_stock,
    current_stock
):
    return max(
        0,
        forecast_demand + safety_stock - current_stock
    )


class TestInventoryCalculations(unittest.TestCase):

    def test_inventory_value(self):
        products = [
            {"current_stock": 10, "purchase_price": 100},
            {"current_stock": 5, "purchase_price": 200}
        ]

        self.assertEqual(
            calculate_inventory_value(products),
            2000
        )

    def test_empty_inventory_value(self):
        self.assertEqual(calculate_inventory_value([]), 0)

    def test_reorder_required(self):
        result = calculate_reorder_quantity(50, 10, 20)
        self.assertEqual(result, 40)

    def test_no_reorder_required(self):
        result = calculate_reorder_quantity(10, 5, 30)
        self.assertEqual(result, 0)

    def test_exact_stock_requirement(self):
        result = calculate_reorder_quantity(20, 5, 25)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
