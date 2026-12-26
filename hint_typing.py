def line_total(price: float, quantity: int) -> float:
    return price * quantity

def describe(name: str, quantity: int) -> str:
    return f"{quantity} x {name}"

def print_label(text: str) -> None:
    print("[" + text + "]")

print_label(describe("pens", 3))
