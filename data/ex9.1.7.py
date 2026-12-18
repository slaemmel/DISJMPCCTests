# Define the objective function
def objective(x):
    return (-8*x[0]-4*x[1]+4*x[2]-40*x[3]+4*x[4])

# Number of variables
seize=17
solution=-26.0

# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[2]),-min(0,x[3]),-min(0,x[4]),
               abs(-x[2]+x[3]+x[4]+x[5]-1),abs(2*x[0]-x[2]+2*x[3]-0.5*x[4]+x[6]-1),abs(2*x[1]+2*x[2]-x[3]-0.5*x[4]+x[7]-1),
               abs(-x[2]+x[8]),abs(-x[3]+x[9]),abs(-x[4]+x[10]),
               abs(-x[11]-x[12]+2*x[13]-x[14]+1), abs(x[11]+2*x[12]-x[13]-x[15]+1),abs(x[11]-0.5*x[12]-0.5*x[13]-x[16]+2),
               abs(min(x[5],x[11])),abs(min(x[6],x[12])),abs(min(x[7],x[13])),abs(min(x[8],x[14])),abs(min(x[9],x[15])),abs(min(x[10],x[16])))
# Define the global constraints
def constraint1(x):
    return -x[2]+x[3]+x[4]+x[5]-1
def constraint2(x):
    return 2*x[0]-x[2]+2*x[3]-0.5*x[4]+x[6]-1
def constraint3(x):
    return 2*x[1]+2*x[2]-x[3]-0.5*x[4]+x[7]-1
def constraint4(x):
    return -x[2]+x[8]
def constraint5(x):
    return -x[3]+x[9]
def constraint6(x):
    return -x[4]+x[10]
def constraint7(x):
    return -x[11]-x[12]+2*x[13]-x[14]+1
def constraint8(x):
    return x[11]+2*x[12]-x[13]-x[15]+1
def constraint9(x):
    return x[11]-0.5*x[12]-0.5*x[13]-x[16]+2
def constraint10(x):
    return x[0]
def constraint11(x):
    return x[1]
def constraint12(x):
    return x[2]
def constraint13(x):
    return x[3]
def constraint14(x):
    return x[4]
def constraint15(x):
    return x[5]
def constraint16(x):
    return x[11]
def constraint17(x):
    return x[6]
def constraint18(x):
    return x[12]
def constraint19(x):
    return x[7]
def constraint20(x):
    return x[13]
def constraint21(x):
    return x[8]
def constraint22(x):
    return x[14]
def constraint23(x):
    return x[9]
def constraint24(x):
    return x[15]
def constraint25(x):
    return x[10]
def constraint26(x):
    return x[16]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'eq', 'fun': constraint6},
    {'type': 'eq', 'fun': constraint7},
    {'type': 'eq', 'fun': constraint8},
    {'type': 'eq', 'fun': constraint9},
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
    {'type': 'ineq', 'fun': constraint22},
    {'type': 'ineq', 'fun': constraint23},
    {'type': 'ineq', 'fun': constraint24},
    {'type': 'ineq', 'fun': constraint25},
    {'type': 'ineq', 'fun': constraint26}
)

# Define the specific constraints

def compconstraint1(x):
    return r(x[5],x[11],t)
def compconstraint2(x):
    return r(x[6],x[12],t)
def compconstraint3(x):
    return r(x[7],x[13],t)
def compconstraint4(x):
    return r(x[8],x[14],t)
def compconstraint5(x):
    return r(x[9],x[15],t)
def compconstraint6(x):
    return r(x[10],x[16],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4},
    {'type': 'ineq', 'fun': compconstraint5},
    {'type': 'ineq', 'fun': compconstraint6}
)