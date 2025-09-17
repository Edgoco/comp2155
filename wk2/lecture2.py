


class Tshirt:
    def __init__(self, size="L", color="grey"):
        self.size = size
        self.color = color
    #getter and setter aka accessors and mutators

    # decorator: disguising method as __________

    @property
    def size(self): return self.__size

    def size_fullname(self):
        if self.size == "S":
            return "Small"
        elif self.size == "M":
            return "Medium"
        else:
            return "Large"

    @size.setter
    def size(self, value):
        if not isinstance(value, str):
            raise ValueError("size must be string")
        elif len(value) < 1 or len(value) > 3:
            raise ValueError("Invalid size entry. Size has too many characters")
        elif value.upper() not in Tshirt.available_sizes():
            raise ValueError(f"{value} is not a valid size")
        self.__size = value.upper()

    @staticmethod
    def available_sizes():
        return "S,M,L,XL".split(",")

    def __str__(self):
        return f"{self.size}{self.color} Tshirt"

    @classmethod
    def undershirt(cls):
        return cls(color="white", size="M")

    def __add__(self, other):
        if not isinstance(other, Tshirt):
            raise ValueError("unsupported operands between Tshirt and " + type(other))

        
        return Tshirt(color=f"{self.color}-{other.color}", size=(self.size+other.size)[:3])


uts = Tshirt.undershirt()
print(uts)

shirt1= Tshirt("M", "grey")
print(shirt1.size, shirt1.color)
print(shirt1)
print(shirt1.size.fullname())
print(Tshirt.available_sizes())