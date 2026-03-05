# Start with some pseudo-code!
# Fizz Buzz
# Print numbers from 1 to 100
# If number divisible by 3 -> print "fizz"
# If number divisible by 5 -> print "buzz"
# If divisible by both 3 and 5 -> print "fizzbuzz"

for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        print("fizzbuzz")
    elif n % 3 == 0:
        print("fizz")
    elif n % 5 == 0:
        print("buzz")
    else:
        print(n)