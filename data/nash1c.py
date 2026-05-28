# Define the objective function
def objective(x):
    return (((x[0] - x[2])**2 + (x[1] - x[3])**2)/2)

# Number of variables
seize=0
y=(10,10,0,0,0,0)
solution=7.8861e-30
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,10-x[0]),-min(0,10-x[1]),abs(-34 + 2*x[2] + (8/3)*x[3]-(-x[4])),abs(-24.25 + 1.25*x[2] + 2*x[3]-(-x[5])),abs(min(-x[1]-x[2]+15,x[4])),abs(min(-x[0]-x[3]+15,x[5])))

# Define the global constraints
def constraint1(x):
    return -34 + 2*x[2] + (8/3)*x[3]-(-x[4])
def constraint2(x):
    return -24.25 + 1.25*x[2] + 2*x[3]-(-x[5])
def constraint3(x):
    return -x[1]-x[2]+15
def constraint4(x):
    return x[4]
def constraint5(x):
    return -x[0]-x[3]+15
def constraint6(x):
    return x[5]
def constraint7(x):
    return x[0]
def constraint8(x):
    return x[1]
def constraint9(x):
    return 10-x[0]
def constraint10(x):
    return 10-x[1]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'ineq', 'fun': constraint3},
    {'type': 'ineq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(-x[1]-x[2]+15,x[4],t)
def ksconstraint2(x):
    return -ks(-x[0]-x[3]+15,x[5],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2}
)

def dconstraint1(x):
    return max(t-(-x[1]-x[2]+15),t-x[4])
def dconstraint2(x):
    return max(t-(-x[0]-x[3]+15),t-x[5])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2}
)

def stconstraint1(x):
    return t-(-x[1]-x[2]+15)*x[4]
def stconstraint2(x):
    return t- (-x[0]-x[3]+15)*x[5]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2}
)