import multiprocessing
import time
import random

def main():
    paras= []
    for id in range (3):
        var1: int = random.randint(1, 100)
        var2: int = random.randint(1, 100)
        var3: int = random.randint(1, 100)
        var4: int = random.randint(1, 100)
        var5: int = random.randint(1, 100)
        vetor = [id,var1,var2,var3,var4,var5]
        paras.append(vetor)
    
    with multiprocessing.Pool(processes=3) as pool:
        pool.map(threads, paras)

def threads(vetor):
    soma: int = 0
    id = vetor[0]
    for valor in vetor[1:]:

        soma += valor
        time.sleep(0.2)

    print("Linha:", id)
    print("Soma:", soma)

if __name__ == "__main__":
    main()