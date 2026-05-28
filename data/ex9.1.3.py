# Define the objective function
def objective(x):
    return (4*x[3]-40*x[4]-4*x[5]-8*x[0]-4*x[1])

# Number of variables
seize=24
solution=-29.2

# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),-min(0,x[2]),-min(0,x[3]),-min(0,x[4]),-min(0,x[5]),-min(0,x[6]),-min(0,x[7]),-min(0,x[8]),
               abs(-x[3]+x[4]+x[5]+x[6]-1),abs(-x[3]+2*x[4]-0.5*x[5]+x[7]+2*x[0]-1),abs(2*x[3]-x[4]-0.5*x[5]+x[8]+2*x[1]-1),
               abs(-x[3] + x[9]), abs(-x[4]+x[10]), abs(-x[5]+x[11]),
               abs(-x[6]+x[12]), abs(-x[7]+x[13]), abs(-x[8]+x[14]),
               abs(1-x[21]-x[22]+2*x[23]-x[15]), abs(1+x[21]+2*x[22]-x[23]-x[16]), abs(2+x[21]-0.5*x[22]-0.5*x[23]-x[17]),
               abs(x[21]-x[18]), abs(x[22]-x[19]),abs(x[23]-x[20]),
               abs(min(x[9],x[15])),abs(min(x[10],x[16])),abs(min(x[11],x[17])),abs(min(x[12],x[18])),abs(min(x[13],x[19])),abs(min(x[14],x[20])))

# Define the global constraints
def constraint1(x):
    return -x[3]+x[4]+x[5]+x[6]-1
def constraint2(x):
    return -x[3]+2*x[4]-0.5*x[5]+x[7]+2*x[0]-1
def constraint3(x):
    return 2*x[3]-x[4]-0.5*x[5]+x[8]+2*x[1]-1
def constraint4(x):
    return -x[3]+x[9]
def constraint5(x):
    return -x[4]+x[10]
def constraint6(x):
    return -x[5]+x[11]
def constraint7(x):
    return -x[6]+x[12]
def constraint8(x):
    return -x[7]+x[13]
def constraint9(x):
    return -x[8]+x[14]
def constraint10(x):
    return 1-x[21]-x[22]+2*x[23]-x[15]
def constraint11(x):
    return 1+x[21]+2*x[22]-x[23]-x[16]
def constraint12(x):
    return 2+x[21]-0.5*x[22]-0.5*x[23]-x[17]
def constraint13(x):
    return x[21]-x[18]
def constraint14(x):
    return x[22]-x[19]
def constraint15(x):
    return x[23]-x[20]
def constraint16(x):
    return x[0]
def constraint17(x):
    return x[1]
def constraint18(x):
    return x[2]
def constraint19(x):
    return x[3]
def constraint20(x):
    return x[4]
def constraint21(x):
    return x[5]
def constraint22(x):
    return x[6]
def constraint23(x):
    return x[7]
def constraint24(x):
    return x[8]
def constraint25(x):
    return x[9]
def constraint26(x):
    return x[15]
def constraint27(x):
    return x[10]
def constraint28(x):
    return x[16]
def constraint29(x):
    return x[11]
def constraint30(x):
    return x[17]
def constraint31(x):
    return x[12]
def constraint32(x):
    return x[18]
def constraint33(x):
    return x[13]
def constraint34(x):
    return x[19]
def constraint35(x):
    return x[14]
def constraint36(x):
    return x[20]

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
    {'type': 'eq', 'fun': constraint10},
    {'type': 'eq', 'fun': constraint11},
    {'type': 'eq', 'fun': constraint12},
    {'type': 'eq', 'fun': constraint13},
    {'type': 'eq', 'fun': constraint14},
    {'type': 'eq', 'fun': constraint15},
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
    {'type': 'ineq', 'fun': constraint27},
    {'type': 'ineq', 'fun': constraint28},
    {'type': 'ineq', 'fun': constraint29},
    {'type': 'ineq', 'fun': constraint30},
    {'type': 'ineq', 'fun': constraint31},
    {'type': 'ineq', 'fun': constraint32},
    {'type': 'ineq', 'fun': constraint33},
    {'type': 'ineq', 'fun': constraint34},
    {'type': 'ineq', 'fun': constraint35},
    {'type': 'ineq', 'fun': constraint36}
)

# Define the specific constraints

def ksconstraint1(x):
    return -ks(x[9],x[15],t)
def ksconstraint2(x):
    return -ks(x[10],x[16],t)
def ksconstraint3(x):
    return -ks(x[11],x[17],t)
def ksconstraint4(x):
    return -ks(x[12],x[18],t)
def ksconstraint5(x):
    return -ks(x[13],x[19],t)
def ksconstraint6(x):
    return -ks(x[14],x[20],t)

ksconstraints = (
    {'type': 'ineq', 'fun': ksconstraint1},
    {'type': 'ineq', 'fun': ksconstraint2},
    {'type': 'ineq', 'fun': ksconstraint3},
    {'type': 'ineq', 'fun': ksconstraint4},
    {'type': 'ineq', 'fun': ksconstraint5},
    {'type': 'ineq', 'fun': ksconstraint6}
)

def dconstraint1(x):
    return max(t-x[9],t-x[15])
def dconstraint2(x):
    return max(t-x[10],t-x[16])
def dconstraint3(x):
    return max(t-x[11],t-x[17])
def dconstraint4(x):
    return max(t-x[12],t-x[18])
def dconstraint5(x):
    return max(t-x[13],t-x[19])
def dconstraint6(x):
    return max(t-x[14],t-x[20])

dconstraints = (
    {'type': 'ineq', 'fun': dconstraint1},
    {'type': 'ineq', 'fun': dconstraint2},
    {'type': 'ineq', 'fun': dconstraint3},
    {'type': 'ineq', 'fun': dconstraint4},
    {'type': 'ineq', 'fun': dconstraint5},
    {'type': 'ineq', 'fun': dconstraint6}
)

def stconstraint1(x):
    return t-x[9]*x[15]
def stconstraint2(x):
    return t-x[10]*x[16]
def stconstraint3(x):
    return t-x[11]*x[17]
def stconstraint4(x):
    return t-x[12]*x[18]
def stconstraint5(x):
    return t- x[13]*x[19]
def stconstraint6(x):
    return t-x[14]*x[20]

stconstraints = (
    {'type': 'ineq', 'fun': stconstraint1},
    {'type': 'ineq', 'fun': stconstraint2},
    {'type': 'ineq', 'fun': stconstraint3},
    {'type': 'ineq', 'fun': stconstraint4},
    {'type': 'ineq', 'fun': stconstraint5},
    {'type': 'ineq', 'fun': stconstraint6}
)