# Define the objective function
def objective(x):
    return ((x[0] + 1)**2 + (x[1] -2.5)**2+(x[2]+1)**2)

# Number of variables
seize=0
y=(1,1,1)
solution=2.0
# Define max violation
def vio(x):
    return max(-min(0,x[2]),abs(min(-np.exp(x[0])+x[1]-np.exp(x[2]),x[0])))

# Define the global constraints
def constraint1(x):
    return x[2]
def constraint2(x):
    return -np.exp(x[0])+x[1]-np.exp(x[2])
def constraint3(x):
    return x[0]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(-np.exp(x[0])+x[1]-np.exp(x[2]),x[0],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1}
)

def dconstraint1(x):
    return max(t-(-np.exp(x[0])+x[1]-np.exp(x[2])),t-x[0])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1}
)

def stconstraint1(x):
    return t-(-np.exp(x[0])+x[1]-np.exp(x[2]))*x[0]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1}
)