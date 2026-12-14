"""
Pattern 1: Right Triangle of Stars

Idea: Row i prints i stars. One loop for rows.

Sample output (n = 5):
*
* *
* * *
* * * *
* * * * *
"""

n = int(input("Enter n (size of pattern): "))

for i in range(1, n + 1):
    print('* ' * i)
