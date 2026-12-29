class Reverse:
    def __init__(self, my_string):
        self.text = my_string  
    def get_reversed(self):
        return self.text[::-1]
obj = Reverse("Hello") 
print(obj.get_reversed())