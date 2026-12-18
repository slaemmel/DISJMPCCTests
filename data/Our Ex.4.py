# Define the objective function
def objective(x):
    return (x[0]**2-x[1]**2-x[1]+x[2]**2+x[2]+(x[3] - 1)**2)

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
def compconstraint1(x):
    return r(x[0]-x[1],x[0]+x[1],t)
def compconstraint2(x):
    return r(x[1]-x[2],x[3],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2}
)