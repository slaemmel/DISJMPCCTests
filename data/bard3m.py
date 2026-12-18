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
def compconstraint1(x):
    return r((2*x[2]+2*x[4])-3*x[5],x[2],t)
def compconstraint2(x):
    return r((-5-x[4])+4*x[5],x[3],t)
def compconstraint3(x):
    return r(x[0]**2-2*x[0]+x[1]**2-2*x[2]+x[3]+3,x[4],t)
def compconstraint4(x):
    return r(x[1]+3*x[2]-4*x[3]-4,x[5],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4}
)