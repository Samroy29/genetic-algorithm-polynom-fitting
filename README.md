Evolutionary algorithm using Grey coding to fit a 4th-degree polynomial to e^x.

### Features
- Population of 150 individuals  
- 32-bit Grey coding per coefficient (a, b, c, d)  
- Elitism (2 %) + Tournament selection + single-point crossover  
- Fitness function = Mean Squared Error over x ∈ [-1, 1]  
- Achieves MSE < 0.0001 after ~10,000 generations

### Visualization
Comparison: e^x vs. best evolved polynomial vs. Taylor series (included Matplotlib plot)

**Technologies:** Python • NumPy • Matplotlib
