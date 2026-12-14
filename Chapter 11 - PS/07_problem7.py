class Vector:
    def __init__(self, l):
        self.l = l

    def __len__(self):
        return len(self.l)  # Since it's a 3D vector, the length is always 3

# Test the implementation
v1 = Vector([1, 2, 3, 4])
print(len(v1))