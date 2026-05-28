# Define the objective function
def objective(x):
    return (((x[0] - 3)**2 + (x[1] - 4)**2+(x[2]-1)**2+(x[3]-1)**2+x[4]**2)/2)

# Number of variables
seize=5
solution=6.59268
# Define max violation
def vio(x):
    return max(-min(0,x[4]),-min(0,10-x[4]),
               abs(min((1+0.2*x[4])*x[0]-(3+1.333*x[4])-0.333*x[2]+2*x[0]*x[3],x[0])),
               abs(min((1+0.1*x[4])*x[1]-x[4]+x[2]+2*x[1]*x[3],x[1])),
               abs(min(0.333*x[0]-x[1]+1-0.1*x[4],x[2])),
               abs(min(9+0.1*x[4]-x[0]**2-x[1]**2,x[3])))

# Define the global constraints
def constraint1(x):
    return (1+0.2*x[4])*x[0]-(3+1.333*x[4])-0.333*x[2]+2*x[0]*x[3]
def constraint2(x):
    return x[0]
def constraint3(x):
    return (1+0.1*x[4])*x[1]-x[4]+x[2]+2*x[1]*x[3]
def constraint4(x):
    return x[1]
def constraint5(x):
    return 0.333*x[0]-x[1]+1-0.1*x[4]
def constraint6(x):
    return x[2]
def constraint7(x):
    return 9+0.1*x[4]-x[0]**2-x[1]**2
def constraint8(x):
    return x[3]
def constraint9(x):
    return x[4]
def constraint10(x):
    return 10-x[4]

globalconstraints=(
    {'type': 'ineq', 'fun': constraint1},
    {'type': 'ineq', 'fun': constraint2},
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
    return -ks((1+0.2*x[4])*x[0]-(3+1.333*x[4])-0.333*x[2]+2*x[0]*x[3],x[0],t)
def ksconstraint2(x):
    return -ks((1+0.1*x[4])*x[1]-x[4]+x[2]+2*x[1]*x[3],x[1],t)
def ksconstraint3(x):
    return -ks(0.333*x[0]-x[1]+1-0.1*x[4],x[2],t)
def ksconstraint4(x):
    return -ks(9+0.1*x[4]-x[0]**2-x[1]**2,x[3],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3},
    {'type': 'ineq', 'fun': ksconstraint4}
)

def dconstraint1(x):
    return max(t-((1+0.2*x[4])*x[0]-(3+1.333*x[4])-0.333*x[2]+2*x[0]*x[3]),t-x[0])
def dconstraint2(x):
    return max(t-((1+0.1*x[4])*x[1]-x[4]+x[2]+2*x[1]*x[3]),t-x[1])
def dconstraint3(x):
    return max(t-(0.333*x[0]-x[1]+1-0.1*x[4]),t-x[2])
def dconstraint4(x):
    return max(t-(9+0.1*x[4]-x[0]**2-x[1]**2),t-x[3])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3},
    {'type': 'ineq', 'fun': dconstraint4}
)

def stconstraint1(x):
    return t-((1+0.2*x[4])*x[0]-(3+1.333*x[4])-0.333*x[2]+2*x[0]*x[3])*x[0]
def stconstraint2(x):
    return t- ((1+0.1*x[4])*x[1]-x[4]+x[2]+2*x[1]*x[3])*x[1]
def stconstraint3(x):
    return t-(0.333*x[0]-x[1]+1-0.1*x[4])*x[2]
def stconstraint4(x):
    return t-(9+0.1*x[4]-x[0]**2-x[1]**2)*x[3]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3},
    {'type': 'ineq', 'fun': stconstraint4}
)