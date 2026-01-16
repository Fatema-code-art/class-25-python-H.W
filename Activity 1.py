class dog:
    species="dogs"

    def __init__(self,name,age):
        self.name= name
        self.age= age

tomy=dog("tomy", 12)
tom=dog("tom", 9)

print("i have two {}".format(tomy.species))
print("number 1 is", (tomy.name),"\n age:",(tomy.age))
print("number 2 is", (tom.name),"\n age:",(tom.age))

