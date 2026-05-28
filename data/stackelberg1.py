# Define the objective function
def objective(x):
    return (0.5*x[0]**2 + 0.5*x[0]*x[1] -95*x[0])

# Number of variables
seize=3
solution=-3266.67

# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,200-x[0]),abs(2*x[1]+0.5*x[0]-100-x[2]),abs(min(x[1],x[2])))

# Define the global constraints
def constraint1(x):
    return 2*x[1]+0.5*x[0]-100-x[2]
def constraint2(x):
    return x[1]
def constraint3(x):
    return x[2]
def constraint4(x):
    return x[0]
def constraint5(x):
    return 200-x[0]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(3*x[0] - x[1] - 3,x[2],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-(3*x[0] - x[1] - 3),t-x[2])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-(3*x[0] - x[1] - 3)*x[2]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)