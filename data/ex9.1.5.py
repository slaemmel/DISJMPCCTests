# Define the objective function
def objective(x):
    return (-x[0]+10*x[1]-x[2])

# Number of variables
seize=13
solution=-1.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[2]),
               abs(x[0]+x[1]+x[3]-1),abs(x[0]+x[2]+x[4]-1),abs(x[1]+x[2]+x[5]-1),abs(-x[1]+x[6]),
               abs(-x[2]+x[7]),abs(x[8]+x[10]-x[11]-1),abs(x[9]+x[10]-x[12]-1),
               abs(min(x[3],x[8])),abs(min(x[4],x[9])),abs(min(x[5],x[10])),abs(min(x[6],x[11])),abs(min(x[7],x[12])))

# Define the global constraints
def constraint1(x):
    return x[0]+x[1]+x[3]-1
def constraint2(x):
    return x[0]+x[2]+x[4]-1
def constraint3(x):
    return x[1]+x[2]+x[5]-1
def constraint4(x):
    return -x[1]+x[6]
def constraint5(x):
    return -x[2]+x[7]
def constraint6(x):
    return x[8]+x[10]-x[11]-1
def constraint7(x):
    return x[9]+x[10]-x[12]-1
def constraint8(x):
    return x[0]
def constraint9(x):
    return x[3]
def constraint10(x):
    return x[8]
def constraint11(x):
    return x[4]
def constraint12(x):
    return x[9]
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
    return x[1]
def constraint20(x):
    return x[2]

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
    {'type': 'ineq', 'fun': constraint20}
)

# Define the specific constraints
def compconstraint1(x):
    return r(x[3],x[8],t)
def compconstraint2(x):
    return r(x[4],x[9],t)
def compconstraint3(x):
    return r(x[5],x[10],t)
def compconstraint4(x):
    return r(x[6],x[11],t)
def compconstraint5(x):
    return r(x[7],x[12],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4},
    {'type': 'ineq', 'fun': compconstraint5}
)