import sympy as sp

x = sp.Symbol("x")
f = sp.sin(x**2 + 3) - (sp.exp(x) - 5 * x**3 + 6 * x**2 -4)
df = sp.diff(f, x)

def newton_raphson(x0, tol=1e-10, max_iter=100):
    curr_x = float(x0)
    for item in range(max_iter): 
        f_val = float(f.subs(x, curr_x).evalf())
        df_val = float(df.subs(x, curr_x).evalf())

        if df_val == 0:
            break

        next_x = curr_x - f_val / df_val

        if abs(next_x - curr_x) < tol: 
            return next_x

        curr_x = next_x 
    return curr_x

initial_guesses = [-1.0, 0.8, 1.3, 7.5]
solutions = [] 

for guess in initial_guesses:
    root = newton_raphson(guess)

    if not any(abs(root -s) < 1e-7 for s in solutions):
        solutions.append(root)

print("Solutions to sin(x^2 + 3) = e^x = - 5x^3 + 6x^2 -4: ")
for i, sol in enumerate(solutions, start =1):
    print(f"x_{i} = {sol: .10f}")