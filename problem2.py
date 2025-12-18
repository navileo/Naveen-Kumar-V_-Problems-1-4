def generate_odd_series(x: int) -> str:
    if x <= 0:
        return ""
    return ", ".join(str(2 * i - 1) for i in range(1, x + 1))

if __name__ == "__main__":
    # Example usage
    print(f"input a = 1, then output : {generate_odd_series(1)}")
    print(f"input a = 2, then output : {generate_odd_series(2)}")
    print(f"input a = 3, then output : {generate_odd_series(3)}")
    print(f"input a = 4, then output : {generate_odd_series(4)}")
    print(f"input a = 5, then output : {generate_odd_series(5)}")