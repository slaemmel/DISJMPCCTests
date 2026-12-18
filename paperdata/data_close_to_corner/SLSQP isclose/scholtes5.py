# Define the objective function
def objective(x):
    return ((x[0]-1)**2+ (x[1]-2)**2+(x[2]+1)**2)

# Number of variables
seize=0
y=(1,1,1)
solution=1.0
# Define max violation
def vio(x):
    return max(abs(min(x[0],x[2])),abs(min(x[1],x[2])))

# Define the global constraints
def constraint1(x):
    return x[0]
def constraint2(x):
    return x[1]
def constraint3(x):
    return x[2]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3}
)

# Define the specific constraints
def compconstraint1(x):
    return r(x[0],x[2],t)
def compconstraint2(x):
    return r(x[1],x[2],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2}
)