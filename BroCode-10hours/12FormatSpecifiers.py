#Format specifiers = {:flags} format a value based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero apd that many speces
# :< = left justify
# :> = right justify
# :^ = center align 
# :+ = use a plus sign to indicate postive value
# := = place sign to lefmost position
# :  = instert sign to leftmost position 
# :  = insert a space before positive numbers
# :, = comma seperator 

price1 = 3.14159
price2 = -987.65
price3 = 12.34

print(f"price 1 is {price1:.2f}")  # if we put .1f then it will print
print(f"price 2 is {price2:.2f}")  # 3.1
print(f"price 3 is {price3:.2f}")

print(f"price 3 is {price3:10}") #it gives 10 space
print(f"price 3 is {price3:010}") #it gives 3 zero  when start


print(f"price 3 is {price3:^10}")
print(f"price 3 is {price3:^10}")
print(f"price 3 is {price3:>10}")

print(f"price 3 is {price3:+10}")
print(f"price 3 is {price3:-10}")
print(f"price 3 is {price3:10}")

#i am little confuse
