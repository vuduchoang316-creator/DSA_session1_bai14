def check_top3():
    for name, f in BOTH:
        got = f(SALES, 3)
        assert got == [("SP03", 120), ("SP01", 95), ("SP05", 95)], f"{name}: top 3 ra {got}"
