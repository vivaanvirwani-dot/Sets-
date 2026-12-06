# Converting a list to a set

sample_list = [1,1,2,2,3,3]

sample_set = set(sample_list)

print(sample_set)

# Show that sets are not indexable
print(sample_set[2])

# Check if an element still exeists in the set
if 4 in sample_set:
    print("Yes")
else:
    print("No")

# Adding element to the set
myset = set([])
myset.add(3)
myset.add(3)
myset.add(2)
myset.add(1)

print(myset)

# Remove the elemnts from the set,

myset.remove(2)
# Throws errors if the element is not present
myset.remove(5)
# Does not throw error if elment is not present
myset.discard(5)

print(myset)

# Set operations 
# 1) Union
# 2) Intesection
# 3)Difference
# 4) Symetric Differnece

"""

a = (1,2,3,4,5)
b = (4,5,6,7,8)

Union means addition of sets
a U b = (1,2,3,4,5,6,7,8)
"""