# Define the objective function
def objective(x):
    return (0.5*(x[1]-2)*(x[1]-2)+0.5*(x[2]-2)*(x[2]-2))

# Number of variables
seize=8
solution=0.5
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[2]),
               abs(-x[0]+x[1]+x[2]),abs(-x[1]+x[3]),abs(-x[2]+x[4]),abs(x[1]+x[7]-x[5]),abs(1+x[7]-x[6]),
               abs(min(x[3],x[5])),abs(min(x[4],x[6])))

# Define the global constraints
def constraint1(x):
    return -x[0]+x[1]+x[2]
def constraint2(x):
    return -x[1]+x[3]
def constraint3(x):
    return -x[2]+x[4]
def constraint4(x):
    return x[1]+x[7]-x[5]
def constraint5(x):
    return 1+x[7]-x[6]
def constraint6(x):
    return x[0]
def constraint7(x):
    return x[1]
def constraint8(x):
    return x[2]
def constraint9(x):
    return x[3]
def constraint10(x):
    return x[5]
def constraint11(x):
    return x[4]
def constraint12(x):
    return x[6]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10},
    {'type': 'ineq', 'fun': constraint11},
    {'type': 'ineq', 'fun': constraint12}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[3],x[5],t)
def ksconstraint2(x):
    return -ks(x[4],x[6],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2}
)

def dconstraint1(x):
    return max(t-x[3],t-x[5])
def dconstraint2(x):
    return max(t-x[4],t-x[6])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2}
)

def stconstraint1(x):
    return t-x[3]*x[5]
def stconstraint2(x):
    return t- x[4]*x[6]


stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2}
)