import platform
import subprocess
import multiprocessing

nome: str = ""
def nomeSO ():
    return platform.system()

def procedimento (nome,servidor, site):
    comando: str = ""
    resultado: str = ""
    saida: str = ""
    linhas = []
    linha: str = ""
    media: str = "" 
    valor: str = ""
    soma: float = 0
    contador: int = 0
    numero: int = 0
    if (nome =="Linux"):
        comando = "ping -4 -c 10 " + site
    elif (nome=="Windows"):
        comando =  "ping -4 -n 10 " + site
    else: 
        print ("Sistema Operacional não suportado")
        return

    resultado = subprocess.run(comando, capture_output=True, text=True, shell=True)
    saida = resultado.stdout
    linhas = saida.splitlines()
    for linha in linhas:
        if (nome == "Windows" and "tempo" in linha):
            valor = linha.split("tempo=")[1]
            valor = valor.split("ms")[0].strip() + " ms"
            print(servidor + " -> " + valor)
            numero = float(valor.replace("ms", "").strip())
            soma += numero
            contador += 1
            
        elif (nome == "Linux" and "time=" in linha):
            valor = linha.split("time=")[1].strip()
            print(servidor + " -> " + valor)
            numero = float(valor.replace(" ms", "").strip())
            soma += numero
            contador += 1
    if (contador > 0):
        media = soma / contador
        print(servidor + " -> Média: " + str(media) + " ms")

def main():
    nome = nomeSO()
    params = [
        (nome, "UOL", "www.uol.com.br"),
        (nome, "Terra", "www.terra.com.br"),
        (nome, "Google", "www.google.com.br")
    ]

    with multiprocessing.Pool(processes=3) as pool:
        pool.starmap(procedimento, params)

if __name__ == "__main__":
    main()
