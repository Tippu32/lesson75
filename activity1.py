items=["a","B","C"]
n=len(items)
total=2**n
print("==power map==")
print("Elements:", items)
print()
print("Mask table (n =",n,"):")
mask=0
while mask < total:
    bit2=(mask >> 2) & 1
    bit1=(mask >> 1) & 1
    bit0=(mask >> 0) & 1
    print(" mask",mask,"-> [C][B][A] =",bit2,bit1,bit0)
    mask=mask+1
print()
print("All subsets (bit probe):")
mask=0
while mask < total:
    subset=[]
    j=0
    while j < n:
        bit=(mask >> j) & 1
        if bit == 1:
            subset.append(items[j])
        j=j+1
    print(" mask",mask,"-> subset =",subset)
    mask=mask+1
print()
def bit_diff(a,b):
    flips=0
    while a > 0 or b > 0:
        last_a=a & 1
        last_b=b & 1
        if last_a != last_b:
            flips=flips+1
        a=a >> 1
        b=b >> 1
    return flips
print("Bit difference between masks:")
print("  diff(12, 15) =", bit_diff(12, 15),"(12=1100,15=1111)")
print("  diff( 21,24) =", bit_diff(21, 24),"(21=10101,24=11000)")
print("  diff(  8,8) =", bit_diff(8, 8),"(8=1000,8=1000)")