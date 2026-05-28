# Define the objective function
def objective(x):
    return (x[0]**2-x[1]**2-x[1]+x[2]**2+(x[3] - 1)**2)

# Number of variables
seize=0
y=(0,0,0,0)
solution=-np.inf
# Define max violation
def vio(x):
    return max(abs(min(x[0]-x[1],x[0]+x[1])),abs(min(x[1]-x[2],x[3])))

# Define the global constraints
def constraint1(x):
    return x[0]-x[1]
def constraint2(x):
    return x[0]+x[1]
def constraint3(x):
    return x[1]-x[2]
def constraint4(x):
    return x[3]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[0]-x[1],x[0]+x[1],t)
def ksconstraint2(x):
    return -ks(x[1]-x[2],x[3],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2}
)

def dconstraint1(x):
    return max(t-(x[0]-x[1]),t-(x[0]+x[1]))
def dconstraint2(x):
    return max(t-(x[1]-x[2]),t-x[3])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2}
)

def stconstraint1(x):
    return t-(x[0]-x[1])*(x[0]+x[1])
def stconstraint2(x):
    return t- (x[1]-x[2])*x[3]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2}
)