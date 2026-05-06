#23-masala
class Oqituvchi:
    def __init__(self, ism, maow):
        self.ism = ism
        self.__maow = maow

    def owir(self, qiymat):
        self.__maow += qiymat

    def kamaytir(self, qiymat):
        self.__maow -= qiymat

    def info(self):
        print(f"Ism: {self.ism}")
        print(f"Maosh: {self.__maow}")

o1 = Oqituvchi("Ali", 3500)
o1.owir(500)
o1.kamaytir(300)
o1.info()
