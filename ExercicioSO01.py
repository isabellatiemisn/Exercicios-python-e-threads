import multiprocessing
import time

def tarefa(id):
    time.sleep(0.5)
    print ("Threads #",id)

def main ():
    i: int = 0
    parametros: int = [0] * 5
    for i in range (5):
        parametros[i] = i
    with multiprocessing.Pool(processes=5) as pool:
        pool.map(tarefa, parametros)

if __name__ == "__main__":
    main()