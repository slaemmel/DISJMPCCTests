# Define the objective function
def objective(x):
    return ((x[0] - 5)**2 + (2*x[1] + 1)**2)

# Number of variables
seize=6
solution=17.0000
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[5]),abs((((2*(x[1]-1) - 1.5*x[0]) - x[2]*(-1)*1) - x[3]*0.5) - x[4]*(-1)*1-x[5]),abs(min(3 * x[0] - x[1] - 3,x[2])),abs(min(-x[0] + 0.5 * x[1] + 4,x[3])),abs(min(- x[0] - x[1] + 7,x[4])))

# Define the global constraints
def constraint1(x):
    return (((2*(x[1]-1) - 1.5*x[0]) - x[2]*(-1)*1) - x[3]*0.5) - x[4]*(-1)*1-x[5]
def constraint2(x):
    return 3*x[0] - x[1] - 3
def constraint3(x):
    return x[2]
def constraint4(x):
    return - x[0] + 0.5*x[1] + 4
def constraint5(x):
    return x[3]
def constraint6(x):
    return - x[0] - x[1] + 7
def constraint7(x):
    return x[4]
def constraint8(x):
    return x[0]
def constraint9(x):
    return x[1]
def constraint10(x):
    return x[5]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10}
)

# Define the specific constraints
def compconstraint1(x):
    return r(3*x[0] - x[1] - 3,x[2],t)
def compconstraint2(x):
    return r(- x[0] + 0.5*x[1] + 4,x[3],t)
def compconstraint3(x):
    return r(- x[0] - x[1] + 7,x[4],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3}
)