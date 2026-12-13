# 1) Store values in `a`, `b`, and `c`.
a = 10
b = 20
c = 20
# 2) Check if `a` is not equal to `b` using `!=` and print the result (True/False).
print (not (a == b))
# 3) Check if `b` is not equal to `c` using `!=` and print the result (True/False).
print (not (b == c))
# 4) Store two strings in `a` and `b`.
a = "python"
b = "coding"
# 5) If `a` is not equal to `b`, print a message saying they are different.
if not (a == b):
    print ("The strings are different")
# 6) Store new numeric values in `a` and `b`.
a = 4
b = 5
# 7) Check this condition: (a equals 1) is not the same as (b equals 5).
#    - If exactly one of these comparisons is True, the condition becomes True.
#    - If the condition is True, print "Hello".
if not (a == 1) == (b == 5):
    print ("Hello")
# 8) Take an integer input from the user and store it in `a`.
a = int(input("Enter a number: "))

# 9) Check if `a` is not divisible by 2 (remainder is not 0).
#    - If true, print that `a` is not an even number (it is odd).
if not (a % 2 == 0):
    print (a, "is not an even number (it is odd).")