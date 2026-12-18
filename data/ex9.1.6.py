# Define the objective function
def objective(x):
    return (-x[0]-3*x[1])

# Number of variables
seize=14
solution=-49.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),
               abs(-x[0]-2*x[1]+x[2]+10),abs(x[0]-2*x[1]+x[3]-6),abs(2*x[0]-x[1]+x[4]-21),abs(x[0]+2*x[1]+x[5]-38),
               abs(-x[0]+2*x[1]+x[6]-18),abs(-x[1]+x[7]),abs(3-2*x[8]-2*x[9]-x[10]+2*x[11]+2*x[12]-x[13]),
               abs(min(x[2],x[8])),abs(min(x[3],x[9])),abs(min(x[4],x[10])),abs(min(x[5],x[11])),abs(min(x[6],x[12])),abs(min(x[7],x[13])))

# Define the global constraints
def constraint1(x):
    return -x[0]-2*x[1]+x[2]+10
def constraint2(x):
    return x[0]-2*x[1]+x[3]-6
def constraint3(x):
    return 2*x[0]-x[1]+x[4]-21
def constraint4(x):
    return x[0]+2*x[1]+x[5]-38
def constraint5(x):
    return -x[0]+2*x[1]+x[6]-18
def constraint6(x):
    return -x[1]+x[7]
def constraint7(x):
    return 3-2*x[8]-2*x[9]-x[10]+2*x[11]+2*x[12]-x[13]
def constraint8(x):
    return x[0]
def constraint9(x):
    return x[1]
def constraint10(x):
    return x[2]
def constraint11(x):
    return x[8]
def constraint12(x):
    return x[3]
def constraint13(x):
    return x[9]
def constraint14(x):
    return x[4]
def constraint15(x):
    return x[10]
def constraint16(x):
    return x[5]
def constraint17(x):
    return x[11]
def constraint18(x):
    return x[6]
def constraint19(x):
    return x[12]
def constraint20(x):
    return x[7]
def constraint21(x):
    return x[13]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'eq', 'fun': constraint6},
    {'type': 'eq', 'fun': constraint7},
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
    {'type': 'ineq', 'fun': constraint21}
)

# Define the specific constraints
def compconstraint1(x):
    return r(x[2],x[8],t)
def compconstraint2(x):
    return r(x[3],x[9],t)
def compconstraint3(x):
    return r(x[4],x[10],t)
def compconstraint4(x):
    return r(x[5],x[11],t)
def compconstraint5(x):
    return r(x[6],x[12],t)
def compconstraint6(x):
    return r(x[7],x[13],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4},
    {'type': 'ineq', 'fun': compconstraint5},
    {'type': 'ineq', 'fun': compconstraint6}
)