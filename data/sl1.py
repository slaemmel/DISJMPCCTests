# Define the objective function
def objective(x):
    return ((x[0] - 2)**2 + x[1]**2)

# Number of variables
seize=8
solution=0.0001

# Define max violation
def vio(x):
    return max(-min(0,x[2]-10),-min(0,1e10-x[2]),-min(0,x[3]-0.01),-min(0,10-x[3]),-min(0,x[4]-0),-min(0,1-x[4]),abs(0.02*x[0] - 10*x[5] - x[6]),abs(2*x[1]-x[5]-x[7]),abs(min(10*x[0]+x[1]-(10+x[2]),x[5])),abs(min(x[0]-(2+x[3]),x[6])),abs(min(x[1]-50*x[4],x[7])))

# Define the global constraints
def constraint1(x):
    return 0.02*x[0] - 10*x[5] - x[6]
def constraint2(x):
    return 2*x[1]-x[5]-x[7]
def constraint3(x):
    return 10*x[0]+x[1]-(10+x[2])
def constraint4(x):
    return x[5]
def constraint5(x):
    return x[0]-(2+x[3])
def constraint6(x):
    return x[6]
def constraint7(x):
    return x[1]-50*x[4]
def constraint8(x):
    return x[7]
def constraint9(x):
    return x[2]-10
def constraint10(x):
    return 1e10-x[2]
def constraint11(x):
    return x[3]-0.01
def constraint12(x):
    return 10-x[3]
def constraint13(x):
    return x[4]-0
def constraint14(x):
    return 1-x[4]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10},
    {'type': 'ineq', 'fun': constraint11},
    {'type': 'ineq', 'fun': constraint12},
    {'type': 'ineq', 'fun': constraint13},
    {'type': 'ineq', 'fun': constraint14}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(10*x[0]+x[1]-(10+x[2]),x[5],t)
def ksconstraint2(x):
    return -ks(x[0]-(2+x[3]),x[6],t)
def ksconstraint3(x):
    return -ks(x[1]-50*x[4],x[7],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3}
)

def dconstraint1(x):
    return max(t-(10*x[0]+x[1]-(10+x[2])),t-x[5])
def dconstraint2(x):
    return max(t-(x[0]-(2+x[3])),t-x[6])
def dconstraint3(x):
    return max(t-(x[1]-50*x[4]),t-x[7])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3}
)

def stconstraint1(x):
    return t-(10*x[0]+x[1]-(10+x[2]))*x[5]
def stconstraint2(x):
    return t- (x[0]-(2+x[3]))*x[6]
def stconstraint3(x):
    return t-(x[1]-50*x[4])*x[7]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3}
)