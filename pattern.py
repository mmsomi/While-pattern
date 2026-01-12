# Arrow pattern using if-else and for loop

rows = 9   # total rows in the arrow
midpoint = rows // 2   # middle row index

for i in range(rows):
    if i <= midpoint:
        # upper half of the arrow (increasing stars)
        print("*" * (i + 1))
    else:
        # lower half of the arrow (decreasing stars)
        print("*" * (rows - i))


*
**
***
****
*****
****
***
**
*
# Arrow pattern with two for loops

# Upper half of the arrow
for i in range(1, 6):   # 1 to 5
    print("*" * i)

# Lower half of the arrow
for i in range(4, 0, -1):   # 4 down to 1
    print("*" * i)
*
**
***
****
*****
****
***
**
*
# Arrow pattern with one for loop

rows = 9   # total rows
midpoint = rows // 2   # middle row index

for i in range(rows):
    if i <= midpoint:
        print("*" * (i + 1))        # increasing stars
    else:
        print("*" * (rows - i))     # decreasing stars
*
**
***
****
*****
****
***
**
*
