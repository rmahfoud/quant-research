from dataclasses import dataclass


@dataclass(frozen=True)
class _Case:
    growth: float = 0.06
    margin: float = 0.16
    discount_rate: float = 0.09
    terminal_growth: float = 0.03
    terminal_return: float = 0.12


def _value(case: _Case) -> tuple[list[tuple[float, ...]], float, float]:
    revenue = 1000.0
    rows = []
    present_cash = 0.0
    for year in range(1, 6):
        previous_revenue = revenue
        revenue *= 1 + case.growth
        profit = revenue * case.margin * 0.75
        reinvestment = revenue * 0.02 + (revenue - previous_revenue) * 0.15
        cash_flow = profit - reinvestment
        present_cash += cash_flow / (1 + case.discount_rate) ** year
        rows.append((float(year), revenue, profit, reinvestment, cash_flow))
    terminal_cash = profit * (1 + case.terminal_growth) * (1 - case.terminal_growth / case.terminal_return)
    terminal_value = terminal_cash / (case.discount_rate - case.terminal_growth)
    present_terminal = terminal_value / (1 + case.discount_rate) ** 5
    enterprise = present_cash + present_terminal
    return rows, enterprise, present_terminal


def _main() -> None:
    rows, enterprise, terminal = _value(_Case())
    print("Year, revenue, NOPAT, reinvestment, FCFF")
    for row in rows:
        print(", ".join(f"{item:.3f}" for item in row))
    print(f"Enterprise {enterprise:.3f}; equity {enterprise - 150:.3f}")
    print(f"Per share {(enterprise - 150) / 100:.3f}")
    print(f"PV explicit {enterprise - terminal:.3f}; PV terminal {terminal:.3f}")
    print(f"Terminal fraction {terminal / enterprise:.3%}")
    for rate in (0.08, 0.09, 0.10):
        values = [(_value(_Case(discount_rate=rate, terminal_growth=g))[1] - 150) / 100 for g in (0.02, 0.03, 0.04)]
        print(f"Sensitivity {rate:.0%}: " + ", ".join(f"{v:.2f}" for v in values))
    for name, case in (
        ("Downside", _Case(0.02, 0.12, 0.10, 0.02, 0.08)),
        ("Base", _Case()),
        ("Upside", _Case(0.09, 0.18, 0.085, 0.03, 0.15)),
    ):
        print(f"{name}: {(_value(case)[1] - 150) / 100:.3f}")
    low, high = 0.0, 0.4
    for _ in range(80):
        middle = (low + high) / 2
        if _value(_Case(margin=middle))[1] < 1750:
            low = middle
        else:
            high = middle
    print(f"Margin implied by price 16: {(low + high) / 2:.6%}")


if __name__ == "__main__":
    _main()
