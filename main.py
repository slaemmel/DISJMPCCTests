from scipy.optimize import minimize
import time
import os
import cyipopt
from Gamssolutions import *
from makeplot import *

# Define the regularizing Ks-function
def ks(a,b,t):
    if a+b>=2*t:
        return (a-t)*(b-t)
    else:
        return -1/2*((a-t)**2+(b-t)**2)

#############################################################################
#Setting Parameters, Loading Data etc.
#############################################################################

# Number of iterations (Only for averaging solving time)
n=10
# Set start- and termination values
tnull=1 #1
tmin=10**(-15) #10**(-15)
sigma=[0.01,0.01,0.0001] #[0.01,0.01,0.0001] [Kanzow-Schwartz,DISJ,Scholtes]
eps=10**(-6) #10**(-6)

# Result.txt delete content and write upcoming results therein
with open("Results.txt", "w"):
    pass
with open("Results.txt", "a") as prntfile:
    print(80 * "=",file=prntfile)

# Load problem-data
problem_path = "data"
py_data = [f for f in os.listdir(problem_path)
     if os.path.isfile(os.path.join(problem_path, f)) and f.endswith(".py")]

# Minimal values of the approaches and overall
opt=[[],[],[]] # Optimal values for SLSQP, IPOPT, and DISJ
optappr=[[] for k in range(7)]
# Max Violations of the approches
maxvio=np.zeros(len(py_data))
maxvioappr=[[] for k in range(7)]
# Solving times of the approches and overall
times=[[],[],[]] # Fastest solving times for SLSQP, IPOPT, and DISJ
timesappr=[[] for k in range(7)]

# Count number of Problems and Files (Purely for convinience)
with open("Results.txt", "a") as prntfile:
    print(f"{len(py_data)} Problems",file=prntfile)


#############################################################################
#Solving
#############################################################################

# Execute problem-data
for pname in py_data:
    p_path = os.path.join(problem_path, pname)

    with open(p_path, "r", encoding="utf-8") as f:
        problem_code = f.read()
    exec(problem_code)

    # Make a list of all constraints
    # [0] - Kanzow-Schwartz
    # [1] - DISJ
    # [2] - Scholtes
    compconstraints=[ksconstraints,dconstraints,stconstraints]
    ksconstraints=np.append(globalconstraints,ksconstraints)
    dconstraints=np.append(globalconstraints,dconstraints)
    stconstraints=np.append(globalconstraints,stconstraints)
    constraints=[ksconstraints,dconstraints,stconstraints]

    #Reset measured Time, optima and violations
    # [0] - SLQSP - Kanzow-Schwartz
    # [1] - SLQSP - DISJ
    # [2] - SLQSP - Scholtes
    # [3] - IPOPT - Kanzow-Schwartz
    # [4] - IPOPT - DISJ
    # [5] - IPOPT - Scholtes
    # [6] - LogMIP - DISJ
    slvtm = np.zeros(7)
    fmin = [np.inf,np.inf,np.inf,np.inf,np.inf,np.inf,np.inf]
    mvio=np.zeros(7)

    # If there is no given starting point chose the origin
    if seize!=0:
        y=np.zeros(seize)
    # For all Approaches: Solve it n times (in order to average out the solving time)
    for i in range(3):
        for j in range(n):
            # (re)set termination and starting value
            t=tnull
            x0=y
            start=time.process_time()
            # solve all problems for the specific starting point
            while True:
                result = minimize(objective,x0,method='SLSQP',constraints= constraints[i])
                x0=result.x
                if vio(x0)<=eps:
                    break
                t = sigma[i] * t
                if t<tmin:
                    break
                while all(compconstraints[i]) and sigma[i]*t>=tmin:
                    t=sigma[i] * t
            # Add up time
            end=time.process_time()
            rntm = 1000 * (end - start)
            slvtm[i] = slvtm[i] + rntm
        # Control feasibility (taking the values of the last iteration)
        if vio(x0)>eps:
            optappr[i]=np.append(optappr[i],np.inf)
            slvtm[i] = np.inf
        else:
            optappr[i]=np.append(optappr[i],result.fun)
            fmin[i]=result.fun
            slvtm[i] = slvtm[i] / n
        # Save maxvio and time
        mvio[i]=vio(x0)
        maxvioappr[i]=np.append(maxvioappr[i],vio(x0))
        timesappr[i]=np.append(timesappr[i],slvtm[i])

        # Do it again for IPOPT
        for j in range(n):
            # reset termination and starting value
            t=tnull
            x0=y
            start=time.process_time()
            # solve all problems for the specific starting point
            while True:
                result = cyipopt.minimize_ipopt(objective,x0,constraints= constraints[i])
                x0=result.x
                if vio(x0)<=eps:
                    break
                t = sigma[i] * t
                if t<tmin:
                    break
                while all(compconstraints[i]) and sigma[i]*t>=tmin:
                    t=sigma[i] * t
            # Add up time
            end=time.process_time()
            rntm = 1000 * (end - start)
            slvtm[i+3] = slvtm[i+3] + rntm
        # Control feasibility (taking the values of the last iteration)
        if vio(x0)>eps:
            optappr[i+3]=np.append(optappr[i+3],np.inf)
            slvtm[i+3] = np.inf
        else:
            optappr[i+3]=np.append(optappr[i+3],result.fun)
            fmin[i+3]=result.fun
            slvtm[i+3] = slvtm[i+3]/n
        # Save maxvio and time
        mvio[i+3]=vio(x0)
        maxvioappr[i+3]=np.append(maxvioappr[i+3],vio(x0))
        timesappr[i+3]=np.append(timesappr[i+3],slvtm[i+3])

    # Add the gams-data
    pname = pname.replace(".py", "")
    slvtm[6] = np.inf
    mvio[6] = gamsvio.get(pname,np.inf)
    if mvio[6]<=eps:
        fmin[6] = gamssol.get(pname,np.inf)
        slvtm[6] = gamstime.get(pname,np.inf)
    optappr[6] = np.append(optappr[6], fmin[6])
    maxvioappr[6] = np.append(maxvioappr[6], mvio[6])
    timesappr[6] = np.append(timesappr[6], slvtm[6])

    # Determine the overall best values and save it
    # 0 -Optimal for SLSQP
    # 1 - Optimal for IPOPT
    # 2 - Optimal for DISJ
    opt[0] = np.append(opt[0], np.min(fmin[:3]))
    opt[1] = np.append(opt[1], np.min(fmin[3:6]))
    opt[2] = np.append(opt[2], min([fmin[1], fmin[4], fmin[6]]))
    times[0]=np.append(times[0], np.min(slvtm[:3]))
    times[1]=np.append(times[1], np.min(slvtm[3:6]))
    times[2]=np.append(times[2], min([slvtm[1], slvtm[4], slvtm[6]]))

    # Print results
    with open("Results.txt", "a") as prntfile:
        print(80 * "=",file=prntfile)
        print(f"{pname.ljust(17)} {y}", file=prntfile)
        print(80 * "=",file=prntfile)
        for col in ["SLSQP            ", "KS(t)", "D(t)", "S(t)", "solution", "LogMIP"]:
            print("{:12s}".format(col), end=" ",file=prntfile)
        print("",file=prntfile)
        print(80 * "=",file=prntfile)
        print("{:12s} {:12.6g} {:12.6g} {:12.6g} {:12.6g} {:>12} ".format("min f(x)    ",fmin[0],fmin[1],fmin[2], solution,fmin[6]),file=prntfile)
        print("{:12s} {:12.4f} {:12.4f} {:12.4f} {:>12} {:>12}".format("\u00F8 Zeit (ms)",slvtm[0],slvtm[1],slvtm[2],"",slvtm[6]),file=prntfile)
        print("{:12s} {:12.6g} {:12.6g} {:12.6g} {:>12} {:>12}".format("Maxvio   ",mvio[0],mvio[1],mvio[2],"",mvio[6]),file=prntfile)
        print(80 * "=", file=prntfile)
        for col in ["IPOPT            ", "KS(t)", "D(t)", "S(t)", "solution", "LogMIP"]:
            print("{:12s}".format(col), end=" ",file=prntfile)
        print("",file=prntfile)
        print(80 * "=",file=prntfile)
        print("{:12s} {:12.6g} {:12.6g} {:12.6g} {:12.6g} {:>12} ".format("min f(x)    ",fmin[3],fmin[4],fmin[5], solution,fmin[6]),file=prntfile)
        print("{:12s} {:12.4f} {:12.4f} {:12.4f} {:>12} {:>12}".format("\u00F8 Zeit (ms)",slvtm[3],slvtm[4],slvtm[5],"",slvtm[6]),file=prntfile)
        print("{:12s} {:12.6g} {:12.6g} {:12.6g} {:>12} {:>12}".format("Maxvio   ",mvio[3],mvio[4],mvio[5],"",mvio[6]),file=prntfile)

#############################################################################
#Visualizing
#############################################################################

makeplot("rel", optappr[:3], opt[0],["Kanzow-Schwartz","Disjunctive","Scholtes","Normalized relative error","SLSQP","SLSQPfxrel"])
makeplot("abs", optappr[:3], opt[0],["Kanzow-Schwartz","Disjunctive","Scholtes","Absolute error","SLSQP","SLSQPfxabs"])
makeplot("rel", optappr[3:6], opt[1],["Kanzow-Schwartz","Disjunctive","Scholtes","Normalized relative error","IPOPT","IPOPTfxrel"])
makeplot("abs", optappr[3:6], opt[1],["Kanzow-Schwartz","Disjunctive","Scholtes","Absolute error","IPOPT","IPOPTfxabs"])
makeplot("rel", [optappr[1],optappr[4],optappr[6]], opt[2],["SLSQP","IPOPT","LogMIP","Normalized relative error","Solver comparison for D(t)","DISJfxrel"])
makeplot("abs", [optappr[1],optappr[4],optappr[6]], opt[2],["SLSQP","IPOPT","LogMIP","Absolute error","Solver comparison for D(t)","DISJfxabs"])
makeplot("rel", timesappr[:3], times[0],["Kanzow-Schwartz","Disjunctive","Scholtes","Relative computational time","SLSQP","SLSQPtime"])
makeplot("rel", timesappr[3:6], times[1],["Kanzow-Schwartz","Disjunctive","Scholtes","Relative computational time","IPOPT","IPOPTtime"])
makeplot("rel", [timesappr[1],timesappr[4],timesappr[6]], times[2],["SLSQP","IPOPT","LogMIP","Relative computational time","Solver comparison for D(t)","DISJtime"])
makeplot("abs", maxvioappr[:3], maxvio,["Kanzow-Schwartz","Disjunctive","Scholtes","Maximum constraint violation","SLSQP","SLSQPmvio"])
makeplot("abs", maxvioappr[3:6], maxvio,["Kanzow-Schwartz","Disjunctive","Scholtes","Maximum constraint violation","IPOPT","IPOPTmvio"])
makeplot("abs", [maxvioappr[1],maxvioappr[4],maxvioappr[6]], maxvio,["SLSQP","IPOPT","LogMIP","Maximum constraint violation","Solver comparison for D(t)","DISJmvio"])
