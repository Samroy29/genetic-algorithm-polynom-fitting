import random
from math import exp
from statistics import mean
import matplotlib.pyplot as plt


def generate_population(n, bit_length=32):
    population = []
    for _ in range(n):
        individual = []
        for _ in range(4):  
            grey_gene = ""
            for _ in range(bit_length):
                grey_gene += str(random.randint(0, 1))
            individual.append(grey_gene)
        population.append(individual)
    return population

def grey_to_binary(grey):
    binary = grey[0]
    for i in range(1, len(grey)):
        binary += str(int(binary[i-1]) ^ int(grey[i]))
    return binary

def binary_dec(bin_str):
    dec = 0
    for i in range(len(bin_str)):
        if bin_str[i] == "1":
            dec += 2 ** (len(bin_str) - 1 - i)
    return dec

def grey_to_real(grey_ind, bit_length=32, qmin=-1, qmax=1):
    binary = grey_to_binary(grey_ind)
    decimal = binary_dec(binary)
    real_val = qmin + ((qmax - qmin) / (2**bit_length - 1)) * decimal
    return real_val

def polynom(x,a,b,c,d):
    return (a*x**3)+(b*x**2)+(c*x)+d

def eval_fit(pop):
    dec_pop = []
    for indiv in pop:
        decoded = []
        for gene in indiv:
            real_val = grey_to_real(gene)
            decoded.append(real_val)
        dec_pop.append(decoded)
    fit_pop = []
    
    for a, b, c, d in dec_pop:
        mse = 0
        n = 0
        for i in range(-100, 101):
            x = i / 100
            mse += (exp(x) - polynom(x,a, b, c, d ))**2
            n += 1
        fit_pop.append(mse / n)

    return fit_pop


def crossing(individual1, individual2):
    chrom1, chrom2 = "", ""
    slice_point = random.randint(0, 127)

    for i in range(4):
        for y in range(32):
            chrom1 += individual1[i][y]
            chrom2 += individual2[i][y]

    swaped1 = chrom1[:slice_point] + chrom2[slice_point:]
    swaped2 = chrom2[:slice_point] + chrom1[slice_point:]

    
    kid1 = []
    kid2 = []
    for start in range(0, 128, 32):
        kid1.append(swaped1[start:start+32])
        kid2.append(swaped2[start:start+32])

    return kid1, kid2

def single_kid_crossing(individual1, individual2):
    chrom1, chrom2 = "", ""
    slice_point = random.randint(0, 127)
    for i in range(4):
        for y in range(32):
            chrom1 += individual1[i][y]
            chrom2 += individual2[i][y]

    swaped1 = chrom1[:slice_point] + chrom2[slice_point:]
    kid1= []
    for start in range(0, 128, 32):
        kid1.append(swaped1[start:start+32])
    return kid1

def elite_selection(population, fits, elit_rate):
    num_of_elit = int(len(population) * elit_rate)
    elite = []
   
    for i in range(int(num_of_elit)):
        fittest = population[0]
        best_index = 0
        for y in range(1, len(population)):
            if fits[y] < fits[best_index]:           
                best_index = y
                fittest = population[y]

        elite.append(fittest)
    
    return elite

def select(population, fitness, selection_rate):
    selected_indi = []
    num_tournaments = int(len(population)*selection_rate)
    for i in range(num_tournaments):
        ind1 = random.randint(0, len(population) - 1)
        ind2 = random.randint(0, len(population) - 1)

        while  ind1 == ind2:
            ind1 = random.randint(0, len(population) - 1)
            ind2 = random.randint(0, len(population) - 1)

        if fitness[ind1] > fitness[ind2]:
            selected_indi.append(population[ind2])
        else:
            selected_indi.append(population[ind1])
    
    return selected_indi

def cross_over(population , xover_rate):
    num_of_crossings = int(xover_rate/2)
    childs = []
    for x in range(num_of_crossings):
        ind1 = random.randint(0, len(population) - 1)
        ind2 = random.randint(0, len(population) - 1)

        while  ind1 == ind2:
            ind1 = random.randint(0, len(population) - 1)
            ind2 = random.randint(0, len(population) - 1)
        

        kidi1, kidi2 = crossing(population[ind1],population[ind2])
        childs.extend([kidi1,kidi2])
    if xover_rate %2 != 0:
        ind1 = random.randint(0, len(population) - 1)
        ind2 = random.randint(0, len(population) - 1)

        while  ind1 == ind2:
            ind1 = random.randint(0, len(population) - 1)
            ind2 = random.randint(0, len(population) - 1)

        childs.append(single_kid_crossing(population[ind1],population[ind2]))
    return childs 


def mutate(pop, mutate_rate):
    mutations = int(round(len(pop) * mutate_rate))
    for _ in range(mutations):
        rnd_ind = random.randint(0, len(pop) - 1)
        
        gene_idx = random.randint(0, 3)
        
        bit_idx = random.randint(0, 31)

        gene = pop[rnd_ind][gene_idx]

        
        if gene[bit_idx] == "0":
            gene = gene[:bit_idx] + "1" + gene[bit_idx+1:]
        else:
            gene = gene[:bit_idx] + "0" + gene[bit_idx+1:]

        # Gene zurücksetzen
        pop[rnd_ind][gene_idx] = gene


            

def main():
   
    means = []
    fittest = []
    gens = []
    generations = 0
    polynoms = []


    population = generate_population(150)
    elit_rate = 0.02
    selection_rate = 0.38
    xover_rate = len(population)-(int(len(population) * selection_rate))
    while generations < 10000:
        print(generations)
        fitness = eval_fit(population)
        best = min(fitness)
        
        means.append(mean(fitness))
        fittest.append(min(fitness))
        gens.append(generations)

        new_pop = elite_selection(population, fitness, elit_rate)
        new_pop += select(population,fitness,selection_rate)
        new_pop += cross_over(population,xover_rate)
        mutate(new_pop, 0.15)

        population = new_pop
        generations += 1
        
        if best < 0.0001:
            print("nach"+str(generations))
            best_ind = population[fitness.index(min(fitness))]  # dein bestes Individuum
            for i in range(len(best_ind)):
               polynoms.append(grey_to_real(best_ind[i]))
               print(polynoms[i])
            print("\n")
            print(best)
            break
    
    wertebereich = []  
    pol = []
    ehochx = []   
    taylor =[]

    for i in range(-100, 101):
        x = i / 100
        wertebereich.append(x)
        pol_val=  polynom(x,a=polynoms[0], b=polynoms[1], c=polynoms[2], d=polynoms[3])
        e = exp(x)
        pol.append(pol_val)
        ehochx.append(e)
        taylor_val = 1 + x + (x**2)/2 + (x**3)/6
        taylor.append(taylor_val)
    
    plt.figure(figsize=(8,5))
    plt.plot(wertebereich, ehochx, color='orange', label='e^x')
    plt.plot(wertebereich, pol, color='blue', label='Bestes Polynom')
    plt.plot(wertebereich,taylor,color="red",label="taylor-Reihe")
    plt.xlabel('x')
    plt.ylabel('Funktionswert')
    plt.title('Vergleich: e^x vs. Bestes Polynom')  
    plt.legend()
    plt.grid(True)
    plt.show()


    

    
   
                    
       
    
  





if __name__ == "__main__":
    main()