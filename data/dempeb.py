# Define the objective function
def objective(x):
    return ((x[0] - 3.5)**2 + (x[1] + 4)**2)

# Number of variables
seize=0
y=[0.183193,0.428106,3.00379] #Starting point
solution=28.25
# Define max violation
def vio(x):
    return max(abs(x[1]-3+2*x[1]*x[2]),abs(min(-(x[1]**2-x[0]),x[2])))
# Define the global constraints
def constraint1(x):
    return x[1]-3+2*x[1]*x[2]
def constraint2(x):
    return -(x[1]**2-x[0])
def constraint3(x):
    return x[2]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(-(x[1]**2-x[0]),x[2],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-(-(x[1]**2-x[0])),t-x[2])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-(-(x[1]**2-x[0]))*x[2]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)