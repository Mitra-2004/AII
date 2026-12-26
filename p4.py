"""Tower of Hanoi: move n disks between three distinct pegs."""
def hanoi(n, source, auxiliary, destination):
    if type(n) is not int or n < 0:
        raise ValueError("Disk count must be a non-negative integer.")
    if n == 0:
        return
    hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    hanoi(n - 1, auxiliary, source, destination)


if __name__ == "__main__":
    try:
        n = int(input("Enter the number of disks: "))
        if not 0 <= n <= 15:
            raise ValueError("Choose 0 to 15 disks for this interactive demo.")
        hanoi(n, "A", "B", "C")
    except ValueError as error:
        print(error)
