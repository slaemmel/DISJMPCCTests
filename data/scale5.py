# Define the objective function
def objective(x):
    return (100*(x[0] - 1)**2 + 100*(x[1] - 1)**2)

# Number of variables
seize=2
solution=100.0
# Define max violation
def vio(x):
    return max(0,abs(min(x[0],x[1])))

# Define the global constraints
def constraint1(x):
    return x[0]
def constraint2(x):
    return x[1]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2}
)

# Define the specific constraints
def compconstraint1(x):
    return r(x[0],x[1],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1}
)