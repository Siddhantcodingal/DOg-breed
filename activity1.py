class Dog:
    def __init__(self,breed,coat,height,type):
        self.breed=breed
        self.coat=coat
        self.height=height
        self.type=type

    def display_info(self):
        print(f"{self.breed}")
        print(f"{self.coat}")
        print(f"{self.height}")
        print(f"{self.type}")

d1=Dog("German Sheperd","Brown and Black",26,"Guard")
d1.display_info()
d2=Dog("Golden Retriever","Golden",25,"Family")
d2.display_info()