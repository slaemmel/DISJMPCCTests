# Define the objective function
def objective(x):
    return ((x[0]-5)*(x[0]-5)+(2*x[1]+1)*(2*x[1]+1))

# Number of variables
seize=10
solution=17.0
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,x[1]),
               abs(-3*x[0]+x[1]+x[2]+3),abs(x[0]-0.5*x[1]+x[3]-4),abs(x[0]+x[1]+x[4]-7),abs(-x[1]+x[5]),abs(2*(x[1]-1)-1.5*x[0]+x[6]-0.5*x[7]+x[8]-x[9]),
               abs(min(x[2],x[6])),abs(min(x[3],x[7])),abs(min(x[4],x[8])),abs(min(x[5],x[9])))

# Define the global constraints
def constraint1(x):
    return -3*x[0]+x[1]+x[2]+3
def constraint2(x):
    return x[0]-0.5*x[1]+x[3]-4
def constraint3(x):
    return x[0]+x[1]+x[4]-7
def constraint4(x):
    return -x[1]+x[5]
def constraint5(x):
    return 2*(x[1]-1)-1.5*x[0]+x[6]-0.5*x[7]+x[8]-x[9]
def constraint6(x):
    return x[0]
def constraint7(x):
    return x[1]
def constraint8(x):
    return x[2]
def constraint9(x):
    return x[6]
def constraint10(x):
    return x[3]
def constraint11(x):
    return x[7]
def constraint12(x):
    return x[4]
def constraint13(x):
    return x[8]
def constraint14(x):
    return x[5]
def constraint15(x):
    return x[9]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'eq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
    {'type': 'ineq', 'fun': constraint7},
    {'type': 'ineq', 'fun': constraint8},
    {'type': 'ineq', 'fun': constraint9},
    {'type': 'ineq', 'fun': constraint10},
    {'type': 'ineq', 'fun': constraint11},
    {'type': 'ineq', 'fun': constraint12},
    {'type': 'ineq', 'fun': constraint13},
    {'type': 'ineq', 'fun': constraint14},
    {'type': 'ineq', 'fun': constraint15}
)

# Define the specific constraints
def compconstraint1(x):
    return r(x[2],x[6],t)
def compconstraint2(x):
    return r(x[3],x[7],t)
def compconstraint3(x):
    return r(x[4],x[8],t)
def compconstraint4(x):
    return r(x[5],x[9],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4}
)