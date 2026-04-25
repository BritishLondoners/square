def square_it_out():
    # Ask user for the range
    start = int(input("Enter the starting number: "))
    end = int(input("Enter the ending number: "))

    # Create list of squares
    squares = [num**2 for num in range(start, end + 1)]

    # Separate odd and even squares
    even_squares = [sq for sq in squares if sq % 2 == 0]
    odd_squares = [sq for sq in squares if sq % 2 != 0]

    # Display results
    print("All squares:", squares)
    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)

# Run the program
square_it_out()
