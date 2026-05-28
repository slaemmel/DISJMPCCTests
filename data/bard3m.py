# Define the objective function
def objective(x):
    return (-x[0]**2 -3*x[1]+x[3]**2-4*x[2])

# Number of variables
seize=6
solution=-12.6787

# Define max violation
def vio(x):
    return max(-min(0,4-(x[0]**2+2*x[1])),-min(0,x[0]),-min(0,x[1]),abs(min((2*x[2]+2*x[4])-3*x[5],x[2])),abs(min((-5-x[4])+4*x[5],x[3])),abs(min(x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3,x[4])),abs(min(x[1]+3*x[2]-4*x[3]-4,x[5])))

# Define the global constraints
def constraint1(x):
    return 4-(x[0]**2+2*x[1])
def constraint2(x):
    return (2*x[2]+2*x[4])-3*x[5]
def constraint3(x):
    return x[2]
def constraint4(x):
    return (-5-x[4])+4*x[5]
def constraint5(x):
    return x[3]
def constraint6(x):
    return x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3
def constraint7(x):
    return x[4]
def constraint8(x):
    return x[1]+3*x[2]-4*x[3]-4 #CC2
def constraint9(x):
    return x[5]
def constraint10(x): ##abhier
    return x[0]
def constraint11(x):
    return x[1]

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
    {'type': 'ineq', 'fun': constraint10},
    {'type': 'ineq', 'fun': constraint11}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks((2*x[2]+2*x[4])-3*x[5],x[2],t)
def ksconstraint2(x):
    return -ks((-5-x[4])+4*x[5],x[3],t)
def ksconstraint3(x):
    return -ks(x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3,x[4],t)
def ksconstraint4(x):
    return -ks(x[1]+3*x[2]-4*x[3]-4,x[5],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3},
    {'type': 'ineq', 'fun': ksconstraint4}
)

def dconstraint1(x):
    return max(t-((2*x[2]+2*x[4])-3*x[5]),t-x[2])
def dconstraint2(x):
    return max(t-((-5-x[4])+4*x[5]),t-x[3])
def dconstraint3(x):
    return max(t-(x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3),t-x[4])
def dconstraint4(x):
    return max(t-(x[1]+3*x[2]-4*x[3]-4),t-x[5])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3},
    {'type': 'ineq', 'fun': dconstraint4}
)

def stconstraint1(x):
    return t-((2*x[2]+2*x[4])-3*x[5])*x[2]
def stconstraint2(x):
    return t- ((-5-x[4])+4*x[5])*x[3]
def stconstraint3(x):
    return t-(x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3)*x[4]
def stconstraint4(x):
    return t- (x[1]+3*x[2]-4*x[3]-4)*x[5]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3},
    {'type': 'ineq', 'fun': stconstraint4}
)