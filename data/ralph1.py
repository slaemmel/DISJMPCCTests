# Define the objective function
def objective(x):
    return (2*x[0]-x[1])

# Number of variables
seize=2
solution=0.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),abs(min(x[1],x[1]-x[0])))

# Define the global constraints
def constraint1(x):
    return x[0]
def constraint2(x):
    return x[1]
def constraint3(x):
    return x[1]-x[0]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[1],x[1]-x[0],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-x[1],t-(x[1]-x[0]))

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-x[1]*(x[1]-x[0])

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)