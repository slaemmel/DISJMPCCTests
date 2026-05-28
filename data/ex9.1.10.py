# Define the objective function
def objective(x):
    return (-2*x[0]+x[1]+0.5*x[2])

# Number of variables
seize=15
solution=-3.25
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[2]),-min(0,x[3]),-min(0,x[4]),-min(0,2-(x[0]+x[1])),
               abs(-2*x[0]+x[2]-x[3]+x[5]+2.5),abs(x[0]-3*x[1]+x[3]+x[6]-2),abs(-x[2]+x[7]),
               abs(-x[3]+x[8]),abs(x[10]-x[12]-4),abs(x[10]+x[11]-x[13]+1),
               abs(min(x[5],x[10])),abs(min(x[6],x[11])),abs(min(x[7],x[12])),abs(min(x[8],x[13])),abs(min(x[9],x[14])))

# Define the global constraints
def constraint1(x):
    return -2*x[0]+x[2]-x[3]+x[5]+2.5
def constraint2(x):
    return x[0]-3*x[1]+x[3]+x[6]-2
def constraint3(x):
    return -x[2]+x[7]
def constraint4(x):
    return -x[3]+x[8]
def constraint5(x):
    return x[10]-x[12]-4
def constraint6(x):
    return x[10]+x[11]-x[13]+1
def constraint7(x):
    return 2-(x[0]+x[1])
def constraint8(x):
    return x[0]
def constraint9(x):
    return x[1]
def constraint10(x):
    return x[2]
def constraint11(x):
    return x[3]
def constraint12(x):
    return x[4]
def constraint13(x):
    return x[5]
def constraint14(x):
    return x[10]
def constraint15(x):
    return x[6]
def constraint16(x):
    return x[11]
def constraint17(x):
    return x[7]
def constraint18(x):
    return x[12]
def constraint19(x):
    return x[8]
def constraint20(x):
    return x[13]
def constraint21(x):
    return x[9]
def constraint22(x):
    return x[14]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'eq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10},
    {'type': 'ineq', 'fun': constraint11},
    {'type': 'ineq', 'fun': constraint12},
    {'type': 'ineq', 'fun': constraint13},
    {'type': 'ineq', 'fun': constraint14},
    {'type': 'ineq', 'fun': constraint15},
    {'type': 'ineq', 'fun': constraint16},
    {'type': 'ineq', 'fun': constraint17},
    {'type': 'ineq', 'fun': constraint18},
    {'type': 'ineq', 'fun': constraint19},
    {'type': 'ineq', 'fun': constraint20},
    {'type': 'ineq', 'fun': constraint21},
    {'type': 'ineq', 'fun': constraint22}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[5],x[10],t)
def ksconstraint2(x):
    return -ks(x[6],x[11],t)
def ksconstraint3(x):
    return -ks(x[7],x[12],t)
def ksconstraint4(x):
    return -ks(x[8],x[13],t)
def ksconstraint5(x):
    return -ks(x[9],x[14],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3},
    {'type': 'ineq', 'fun': ksconstraint4},
    {'type': 'ineq', 'fun': ksconstraint5}
)

def dconstraint1(x):
    return max(t-x[5],t-x[10])
def dconstraint2(x):
    return max(t-x[6],t-x[11])
def dconstraint3(x):
    return max(t-x[7],t-x[12])
def dconstraint4(x):
    return max(t-x[8],t-x[13])
def dconstraint5(x):
    return max(t-x[9],t-x[14])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3},
    {'type': 'ineq', 'fun': dconstraint4},
    {'type': 'ineq', 'fun': dconstraint5}
)

def stconstraint1(x):
    return t-x[5]*x[10]
def stconstraint2(x):
    return t-x[6]*x[11]
def stconstraint3(x):
    return t-x[7]*x[12]
def stconstraint4(x):
    return t-x[8]*x[13]
def stconstraint5(x):
    return t-x[9]*x[14]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3},
    {'type': 'ineq', 'fun': stconstraint4},
    {'type': 'ineq', 'fun': stconstraint5}
)