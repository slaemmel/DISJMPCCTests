# Define the objective function
def objective(x):
    return (0.5*((x[0] - 1)**2 + (x[1]-1)**2))

# Number of variables
seize=0
y=(0.0001,0.0001)
solution=0.5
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
def ksconstraint1(x):
    return -ks(x[0],x[1],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-x[0],t-x[1])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-x[0]*x[1]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)