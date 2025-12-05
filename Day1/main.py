from secret_entrance import crack_it

def main():
    print("Hello from day1!")
    zero_land, zero_touch = crack_it()
    print(f"Number of times landing on zero: {zero_land}")
    print(f"Number of times crossing zero: {zero_touch}")


if __name__ == "__main__":
    main()
