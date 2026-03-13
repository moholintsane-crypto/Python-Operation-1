class Square:
    def __init__(self, side_length):
        self.side_length = side_length

    def area(self):
        return self.side_length ** 2

    def perimeter(self):
        return 4 * self.side_length
if __name__ == "__main__":
    try:
        side_length = float(input("Enter the length of the square's side: "))
        square = Square(side_length)
        print(f"The area of the square is: {square.area()}")
        print(f"The perimeter of the square is: {square.perimeter()}")

    except ValueError:
        print("Invalid input. Please enter a numerical value for the side length.")