class parrots:
    species = 'bird'
    def __init__(self, age, color):
        self.age = age
        self.color = color

blu = parrots(10, 'blue')
woo = parrots(25, 'yellow')

print("Blu is {} years old and {} in color".format(blu.age,blu.color))
print("Woo is {} years old and {} in color".format(woo.age,woo.color))

print("Blue is a",blu.species)
print("Woo is a",woo.species)