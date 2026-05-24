import numpy as np


def gerar_grid_aleatorio_total(condicoes,escala_x,escala_y,N):
    aprovado = len(condicoes)
    grid_real = []
    total = 0
    while total<N:
        grid = np.random.normal(scale=[escala_x,escala_y],size=[N,2])
        for i in range(N):
            contador = 0
            for condicao in condicoes:
                if condicao(grid[i,0],grid[i,1]):
                    contador +=1
            if contador == aprovado:
                grid_real.append(grid[i,:])
                total+=1
                if total==N:
                    break
    return np.array(grid_real)


def gerar_grid_aleatorio(condicoes,limites_x,limites_y,N):
    aprovado = len(condicoes)
    grid_real = []
    total = 0
    while total<N:
        grid = np.random.uniform([limites_x[0],limites_y[0]],[limites_x[1],limites_y[1]],size=[N,2])
        for i in range(N):
            contador = 0
            for condicao in condicoes:
                if condicao(grid[i,0],grid[i,1]):
                    contador +=1
            if contador == aprovado:
                grid_real.append(grid[i,:])
                total+=1
                if total==N:
                    break
    return np.array(grid_real)

def fazer_paredes(funcoes_x,limites_x,funcoes_y,limites_y,N_x,N_y):
    paredes = []
    cont = 0
    if funcoes_x != None:
        for funcao in funcoes_x:
            x = np.linspace(limites_x[cont][0],limites_x[cont][1],N_x)
            y = funcao(x)
            parede = np.stack((x,y),axis=1)
            paredes.append(parede)
            cont+=1
        cont = 0
    if funcoes_y != None:
        for funcao in funcoes_y:
            y = np.linspace(limites_y[cont][0],limites_y[cont][1],N_y)
            x = funcao(y)
            parede = np.stack((x,y),axis=1)
            paredes.append(parede)
            cont+=1
    return np.concatenate(paredes)