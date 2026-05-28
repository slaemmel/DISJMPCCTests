# Define the objective function
def objective(x):
    return ((x[0]-3)*(x[0]-3) +(x[1]-2)*(x[1]-2))

# Number of variables
seize=8
solution=6.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,8-x[0]),
               abs(-2*x[0]+x[1]+x[2]-1),abs(x[0]-2*x[1]+x[3]-2),abs(x[0]+2*x[1]+x[4]-14),abs(2*(x[1]-5)+x[5]-2*x[6]+2*x[7]),
               abs(min(x[2],x[5])),abs(min(x[3],x[6])),abs(min(x[4],x[7])))

# Define the global constraints
def constraint1(x):
    return -2*x[0]+x[1]+x[2]-1
def constraint2(x):
    return x[0]-2*x[1]+x[3]-2
def constraint3(x):
    return x[0]+2*x[1]+x[4]-14
def constraint4(x):
    return 2*(x[1]-5)+x[5]-2*x[6]+2*x[7]
def constraint5(x):
    return x[0]
def constraint6(x):
    return 8-x[0]
def constraint7(x):
    return x[2]
def constraint8(x):
    return x[5]
def constraint9(x):
    return x[3]
def constraint10(x):
    return x[6]
def constraint11(x):
    return x[4]
def constraint12(x):
    return x[7]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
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
    return -ks(x[2],x[5],t)
def ksconstraint2(x):
    return -ks(x[3],x[6],t)
def ksconstraint3(x):
    return -ks(x[4],x[7],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3}
)

def dconstraint1(x):
    return max(t-x[2],t-x[5])
def dconstraint2(x):
    return max(t-x[3],t-x[6])
def dconstraint3(x):
    return max(t-x[4],t-x[7])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3}
)

def stconstraint1(x):
    return t-x[2]*x[5]
def stconstraint2(x):
    return t- x[3]*x[6]
def stconstraint3(x):
    return t-x[4]*x[7]


stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3}
)