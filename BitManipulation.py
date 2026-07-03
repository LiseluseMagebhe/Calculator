# Calculator v.0.1

# I am making a calculator. Sure everyone makes calculators but mine is with a single constraint.
# What is it? I have to create it with Bit Manipulation alone.

def addition(a, b) :
    # Setting the table
    carry = a&b;
    add = a^b;

    for i in range(3):
        # Make a = a&b
        a = add;
        # Make b = a^b << 1
        b = carry<<1;
        
        # Make the carry and add the new values that a and b are
        carry = a&b;
        add = a^b;
        
    return add;

def subtraction(a,b) :
    # Flip the negative one.
    b = ~b;
    # Add 1 to flip
    sub = addition(b,1);
    # Add sub to the original
    sub = addition(a,sub);
    sub &= 0x7f; # sub & 0111 1111
    return sub;

print(addition(1,2));
print(subtraction(10,2));

#Didn't get as far as I wanted with the calc (calc is short for calculator), 