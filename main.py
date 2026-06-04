def calculate_fizz(n):
    final = ""
    if n % 3 == 0:
        final += "Fizz"
    if n % 5 == 0:
        final += "Buzz"
    if n % 7 == 0:
        final += "Bazz"


def fizzbuzz(n):
    for i in range(n):
        print(calculate_fizz(i))


if __name__ == "__main__":
    fizzbuzz(100)