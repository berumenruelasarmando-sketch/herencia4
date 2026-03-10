from herencia2.pez import Pez
from herencia2.perro import Perro
from herencia2.gato import Gato


def main():
    
    pez1 = Pez("Pez", "Nemo", 4)
    print(pez1)
    pez1.respirar()
    pez1.nadar()
    
    print("***************")
    
    perro1 = Perro("Perro", "Max", 500)
    print(perro1)
    perro1.respirar()
    perro1.ladrar()
    
    print("***************")
    
    gato1 = Gato("Gato", "Michi", 40)
    print(gato1)
    gato1.respirar()
    gato1.maullar()


if __name__ == "__main__":
    main()