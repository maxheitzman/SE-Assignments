def fibonacci(n):
  
    first_term = 0
    second_term = 1

    # Initialize an empty list to store the Fibonacci numbers
    fib_series = []

    # Generate and append each term in the Fibonacci series
    for i in range(n)
        # Append the current term to the series
        fib_series.append(first_term)

        # Calculate the next term as the sum of the previous two terms
        next_term = first_term + second_term

        # Update the values of firstTerm and secondTerm for the next iteration
        first_term = second_term
        second_term = next_term

    # Convert the Fibonacci series to a string, separated by commas
    fib_series_str = ", ".join(map(str, fib_series))

    return f"The XYZ Series till {n} terms: {fib_series_str}"