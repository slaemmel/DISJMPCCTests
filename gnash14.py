# parameters
gnashc=[10,8,6,4,2]
gnashK=[5,5,5,5,5]
gnashb=[1.2,1.1,1.0,0.9,0.8]
gnashL=150
gnashg=1.7
gnashgg=5000**(1/gnashg)

def gnashQ(x):
    return x[0]+x[1]+x[2]+x[3]+x[4]

# Define the objective function
def objective(x):
    return (gnashc[0]*x[0]+gnashb[0]/(gnashb[0]+1)*gnashK[0]**(-1/gnashb[0])*x[0]**((1+gnashb[0])/gnashb[0])-x[0]*(gnashgg*gnashQ(x)**(-1/gnashg)))

# Number of variables
seize=0
y=(75,0,0,0,0,0,0,0,0,0,0,0,0)
solution=-0.179046
# Define max violation
def vio(x):
    return max(-min(0,x[0]),-min(0,gnashL-x[0]),
               abs((gnashc[1]+gnashK[1]**(-1/gnashb[1])*x[1])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[1]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[5]-x[6])),
               abs((gnashc[2]+gnashK[2]**(-1/gnashb[2])*x[2])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[2]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[7]-x[8])),
               abs((gnashc[3]+gnashK[3]**(-1/gnashb[3])*x[3])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[3]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[9]-x[10])),
               abs((gnashc[4]+gnashK[4]**(-1/gnashb[4])*x[4])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[4]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[11]-x[12])),
               abs(min(x[1],x[5])),abs(min(gnashL-x[1],x[6])),abs(min(x[2],x[7])),abs(min(gnashL-x[2],x[8])),
               abs(min(x[3],x[9])),abs(min(gnashL-x[3],x[10])),abs(min(x[4],x[11])),abs(min(gnashL-x[4],x[12])))

# Define the global constraints
def constraint1(x):
    return (gnashc[1]+gnashK[1]**(-1/gnashb[1])*x[1])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[1]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[5]-x[6])
def constraint2(x):
    return (gnashc[2]+gnashK[2]**(-1/gnashb[2])*x[2])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[2]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[7]-x[8])
def constraint3(x):
    return (gnashc[3]+gnashK[3]**(-1/gnashb[3])*x[3])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[3]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[9]-x[10])
def constraint4(x):
    return (gnashc[4]+gnashK[4]**(-1/gnashb[4])*x[4])-(gnashgg*gnashQ(x)**(-1/gnashg))-x[4]*(-1/gnashg*gnashgg*gnashQ(x)**(-1-1/gnashg))-(x[11]-x[12])
def constraint5(x):
    return x[1]
def constraint6(x):
    return x[5]
def constraint7(x):
    return gnashL-x[1]
def constraint8(x):
    return x[6]
def constraint9(x):
    return x[2]
def constraint10(x):
    return x[7]
def constraint11(x):
    return gnashL-x[2]
def constraint12(x):
    return x[8]
def constraint13(x):
    return x[3]
def constraint14(x):
    return x[9]
def constraint15(x):
    return gnashL-x[3]
def constraint16(x):
    return x[10]
def constraint17(x):
    return x[4]
def constraint18(x):
    return x[11]
def constraint19(x):
    return gnashL-x[4]
def constraint20(x):
    return x[12]
def constraint21(x):
    return x[0]
def constraint22(x):
    return gnashL-x[0]

globalconstraints=(
    {'type': 'eq', 'fun': constraint1},
    {'type': 'eq', 'fun': constraint2},
    {'type': 'eq', 'fun': constraint3},
    {'type': 'eq', 'fun': constraint4},
    {'type': 'ineq', 'fun': constraint5},
    {'type': 'ineq', 'fun': constraint6},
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
def compconstraint1(x):
    return r(x[1],x[5],t)
def compconstraint2(x):
    return r(gnashL-x[1],x[6],t)
def compconstraint3(x):
    return r(x[2],x[7],t)
def compconstraint4(x):
    return r(gnashL-x[2],x[8],t)
def compconstraint5(x):
    return r(x[3],x[9],t)
def compconstraint6(x):
    return r(gnashL-x[3],x[10],t)
def compconstraint7(x):
    return r(x[4],x[11],t)
def compconstraint8(x):
    return r(gnashL-x[4],x[12],t)

compconstraints = (
    {'type': 'ineq', 'fun': compconstraint1},
    {'type': 'ineq', 'fun': compconstraint2},
    {'type': 'ineq', 'fun': compconstraint3},
    {'type': 'ineq', 'fun': compconstraint4},
    {'type': 'ineq', 'fun': compconstraint5},
    {'type': 'ineq', 'fun': compconstraint6},
    {'type': 'ineq', 'fun': compconstraint7},
    {'type': 'ineq', 'fun': compconstraint8}
)