# Define the objective function
def objective(x):
    return ((x[0] - 1 -x[1])**2)

# Number of variables
seize=2
solution=0.0
# Define max violation
def vio(x):
    return max(-min(0,2-x[0]**2),-min(0,3-((x[0]-1)**2 + (x[1]-1)**2)),-min(0,x[0]+1),-min(0,2-x[0]),abs(min(x[1] - x[0]**2 + 1,x[1])))

# Define the global constraints
def constraint1(x):
    return 2-x[0]**2
def constraint2(x):
    return 3-((x[0]-1)**2 + (x[1]-1)**2)
def constraint3(x):
    return x[0]+1
def constraint4(x):
    return 2-x[0]
def constraint5(x):
    return x[1]
def constraint6(x):
    return x[1] - x[0]**2 + 1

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
    return -ks(x[1] - x[0]**2 + 1,x[1],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-(x[1] - x[0]**2 + 1),t-x[1])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-(x[1] - x[0]**2 + 1)*x[1]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)