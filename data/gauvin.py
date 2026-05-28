# Define the objective function
def objective(x):
    return (x[0]**2+(x[1]-10)**2)

# Number of variables
seize=0
y=(7.5,0,1)
solution=20.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,15-x[0]),abs(min(4*(x[0]+2*x[1]-30)+x[2],x[1])),abs(min(20-x[0]-x[1],x[2])))

# Define the global constraints
def constraint1(x):
    return 4*(x[0]+2*x[1]-30)+x[2]
def constraint2(x):
    return x[1]
def constraint3(x):
    return 20-x[0]-x[1]
def constraint4(x):
    return x[2]
def constraint5(x):
    return x[0]
def constraint6(x):
    return 15-x[0]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(4*(x[0]+2*x[1]-30)+x[2],x[1],t)
def ksconstraint2(x):
    return -ks(20-x[0]-x[1],x[2],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2}
)

def dconstraint1(x):
    return max(t-(4*(x[0]+2*x[1]-30)+x[2]),t-x[1])
def dconstraint2(x):
    return max(t-(20-x[0]-x[1]),t-x[2])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2}
)

def stconstraint1(x):
    return t-(4*(x[0]+2*x[1]-30)+x[2])*x[1]
def stconstraint2(x):
    return t- (20-x[0]-x[1])*x[2]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2}
)