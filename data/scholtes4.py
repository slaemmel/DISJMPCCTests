# Define the objective function
def objective(x):
    return (x[0]+ x[1]-x[2])

# Number of variables
seize=0
y=(0,1,0)
solution=-3.07336e-7
# Define max violation
def vio(x):
    return max(-min(0,-(-4*x[0]+x[2])),-min(0,-(-4*x[1]+x[2])),abs(min(x[0],x[1])))

# Define the global constraints
def constraint1(x):
    return x[0]
def constraint2(x):
    return x[1]
def constraint3(x):
    return -(-4*x[0]+x[2])
def constraint4(x):
    return -(-4*x[1]+x[2])

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4}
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