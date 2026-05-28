# Define the objective function
def objective(x):
    return (-4*x[0]*x[1]+3*x[1]+2*x[0]+1)

# Number of variables
seize=6
solution=1.5
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,1-x[0]),
               abs(-x[1]+x[2]),abs(x[1]+x[3]-1),abs(-(1-4*x[0])-x[4]+x[5]),
               abs(min(x[2],x[4])),abs(min(x[3],x[5])))

# Define the global constraints
def constraint1(x):
    return -x[1]+x[2]
def constraint2(x):
    return x[1]+x[3]-1
def constraint3(x):
    return -(1-4*x[0])-x[4]+x[5]
def constraint4(x):
    return 1-x[0]
def constraint5(x):
    return x[0]
def constraint6(x):
    return x[1]
def constraint7(x):
    return x[2]
def constraint8(x):
    return x[4]
def constraint9(x):
    return x[3]
def constraint10(x):
    return x[5]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[2],x[4],t)
def ksconstraint2(x):
    return -ks(x[3],x[5],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2}
)

def dconstraint1(x):
    return max(t-x[2],t-x[4])
def dconstraint2(x):
    return max(t-x[3],t-x[5])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2}
)

def stconstraint1(x):
    return t-x[2]*x[4]
def stconstraint2(x):
    return t- x[3]*x[5]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2}
)