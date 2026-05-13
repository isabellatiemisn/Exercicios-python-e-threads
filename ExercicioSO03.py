import multiprocessing
import time
import random


def corrida (id):
    total: int = 50
    distancia: int = 0
    print("Sapo",id, "iniciou a corrida\n")
    while distancia < total:
        salto = random.randint(0,5)
        distancia += salto
        print ("Sapo:",id, "saltou:",salto,"cm. Com o total percorrido de:",distancia,"cm!\n")
        time.sleep(0.5)
    print ("Sapo",id,"chegou na linha de chegada!\n")

def main ():

    sapos = [0,1,2,3,4]
    with multiprocessing.Pool(processes=5) as pool:
        pool.map(corrida, sapos)

if __name__ == "__main__":
    main()