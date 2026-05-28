# Define the objective function
def objective(x):
    return (2*x[0] +2*x[1]-3*x[2]-3*x[3]-60)

# Number of variables
seize=16
solution=-55.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]-1),-min(0,50-x[0]),-min(0,x[1]-1),-min(0,50-x[1]),-min(0,x[2]+8),-min(0,x[3]+8),-min(0,40-(x[0]+x[1]+x[2]-2*x[3])),
               abs(-x[0]+2*x[2]+x[4]+10),abs(-x[1]+2*x[3]+x[5]+10),abs(-x[2]+x[6]-10),abs(x[2]+x[7]-20),
               abs(-x[3]+x[8]-10),abs(x[3]+x[9]-20),abs(2*(x[2]-x[0]+20)+2*x[10]-x[12]+x[13]),abs(2*(x[3]-x[1]+20)+2*x[11]-x[14]+x[15]),
               abs(min(x[4],x[10])),abs(min(x[5],x[11])),abs(min(x[6],x[12])),abs(min(x[7],x[13])),abs(min(x[8],x[14])),abs(min(x[9],x[15])))

# Define the global constraints
def constraint1(x):
    return -x[0]+2*x[2]+x[4]+10
def constraint2(x):
    return -x[1]+2*x[3]+x[5]+10
def constraint3(x):
    return -x[2]+x[6]-10
def constraint4(x):
    return x[2]+x[7]-20
def constraint5(x):
    return -x[3]+x[8]-10
def constraint6(x):
    return x[3]+x[9]-20
def constraint7(x):
    return 2*(x[2]-x[0]+20)+2*x[10]-x[12]+x[13]
def constraint8(x):
    return 2*(x[3]-x[1]+20)+2*x[11]-x[14]+x[15]
def constraint9(x):
    return x[0]-1
def constraint10(x):
    return 50-x[0]
def constraint11(x):
    return x[1]-1
def constraint12(x):
    return 50-x[1]
def constraint13(x):
    return x[2]+8
def constraint14(x):
    return x[3]+8
def constraint15(x):
    return 40-(x[0]+x[1]+x[2]-2*x[3])
def constraint16(x):
    return x[4]
def constraint17(x):
    return x[10]
def constraint18(x):
    return x[5]
def constraint19(x):
    return x[11]
def constraint20(x):
    return x[6]
def constraint21(x):
    return x[12]
def constraint22(x):
    return x[7]
def constraint23(x):
    return x[13]
def constraint24(x):
    return x[8]
def constraint25(x):
    return x[14]
def constraint26(x):
    return x[9]
def constraint27(x):
    return x[15]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'eq', 'fun': constraint6},
    {'type': 'eq', 'fun': constraint7},
    {'type': 'eq', 'fun': constraint8},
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
    {'type': 'ineq', 'fun': constraint22},
    {'type': 'ineq', 'fun': constraint23},
    {'type': 'ineq', 'fun': constraint24},
    {'type': 'ineq', 'fun': constraint25},
    {'type': 'ineq', 'fun': constraint26},
    {'type': 'ineq', 'fun': constraint27}
)

# Define the specific constraints
def ksconstraint1(x):
    return -ks(x[4],x[10],t)
def ksconstraint2(x):
    return -ks(x[5],x[11],t)
def ksconstraint3(x):
    return -ks(x[6],x[12],t)
def ksconstraint4(x):
    return -ks(x[7],x[13],t)
def ksconstraint5(x):
    return -ks(x[8],x[14],t)
def ksconstraint6(x):
    return -ks(x[9],x[15],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3},
    {'type': 'ineq', 'fun': ksconstraint4},
    {'type': 'ineq', 'fun': ksconstraint5},
    {'type': 'ineq', 'fun': ksconstraint6}
)

def dconstraint1(x):
    return max(t-x[4],t-x[10])
def dconstraint2(x):
    return max(t-x[5],t-x[11])
def dconstraint3(x):
    return max(t-x[6],t-x[12])
def dconstraint4(x):
    return max(t-x[7],t-x[13])
def dconstraint5(x):
    return max(t-x[8],t-x[14])
def dconstraint6(x):
    return max(t-x[9],t-x[15])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3},
    {'type': 'ineq', 'fun': dconstraint4},
    {'type': 'ineq', 'fun': dconstraint5},
    {'type': 'ineq', 'fun': dconstraint6}
)

def stconstraint1(x):
    return t-x[4]*x[10]
def stconstraint2(x):
    return t- x[5]*x[11]
def stconstraint3(x):
    return t-x[6]*x[12]
def stconstraint4(x):
    return t-x[7]*x[13]
def stconstraint5(x):
    return t-x[8]*x[14]
def stconstraint6(x):
    return t-x[9]*x[15]


stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3},
    {'type': 'ineq', 'fun': stconstraint4},
    {'type': 'ineq', 'fun': stconstraint5},
    {'type': 'ineq', 'fun': stconstraint6}
)