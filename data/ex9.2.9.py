# Define the objective function
def objective(x):
    return (x[0]+x[2])

# Number of variables
seize=9
solution=2.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]-2),-min(0,4-x[0]),-min(0,x[1]),-min(0,x[2]),
               abs(x[0]-x[1]-x[2]+x[3]+4),abs(-x[1]+x[4]),abs(-x[2]+x[5]),abs(-x[6]-x[7]+2),abs(-x[6]-x[8]+x[0]),
               abs(min(x[3],x[6])),abs(min(x[4],x[7])),abs(min(x[5],x[8])))

# Define the global constraints
def constraint1(x):
    return x[0]-x[1]-x[2]+x[3]+4
def constraint2(x):
    return -x[1]+x[4]
def constraint3(x):
    return -x[2]+x[5]
def constraint4(x):
    return -x[6]-x[7]+2
def constraint5(x):
    return -x[6]-x[8]+x[0]
def constraint6(x):
    return x[0]-2
def constraint7(x):
    return 4-x[0]
def constraint8(x):
    return x[1]
def constraint9(x):
    return x[2]
def constraint10(x):
    return x[3]
def constraint11(x):
    return x[6]
def constraint12(x):
    return x[4]
def constraint13(x):
    return x[7]
def constraint14(x):
    return x[5]
def constraint15(x):
    return x[8]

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
    {'type': 'ineq', 'fun': constraint12},
    {'type': 'ineq', 'fun': constraint13},
    {'type': 'ineq', 'fun': constraint14},
    {'type': 'ineq', 'fun': constraint15}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[3],x[6],t)
def ksconstraint2(x):
    return -ks(x[4],x[7],t)
def ksconstraint3(x):
    return -ks(x[5],x[8],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3}
)

def dconstraint1(x):
    return max(t-x[3],t-x[6])
def dconstraint2(x):
    return max(t-x[4],t-x[7])
def dconstraint3(x):
    return max(t-x[5],t-x[8])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3}
)

def stconstraint1(x):
    return t-x[3]*x[6]
def stconstraint2(x):
    return t- x[4]*x[7]
def stconstraint3(x):
    return t-x[5]*x[8]


stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3}
)