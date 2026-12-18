from scipy.optimize import minimize
import time
import os
import cyipopt
from Gamssolutions import *
from makeplot import *

#############################################################################
# Setting Regularizations
#############################################################################

# Define the regularizing functions (Constraint is of the form R(a,b,t)>=0)
def r1(a,b,t): # Kanzow-Schwartz
    if a+b>=2*t:
        return -(a-t)*(b-t)
    else:
        return 1/2*((a-t)**2+(b-t)**2)

def r2(a,b,t): # DISJ
    return max(t-a,t-b)

def r3(a,b,t): # Scholtes
    return t-a*b

# Group them together, set labels for result.txt (rname) and plot (rlabel)
regul=[r1,r2,r3]
disj=2 # Position of the disjunctive regularization (Important if solver 2 is set to 1 / a solver-comparison is required) (Count from 1)
rname=["KS(t)","D(t)","S(t)"] # ["KS(t)","D(t)","S(t)"]
rlabel=["Kanzow-Schwartz","Disjunctive","Scholtes"] # ["Kanzow-Schwartz","Disjunctive","Scholtes"]

#############################################################################
# Setting Parameters
#############################################################################

# Number of iterations (If non-random: only for averaging solving time, if random: number of starting points to investigate)
iter=10
# Number of regularization to test
nreg=len(regul)
# Set start- and termination values
tnull=[1,1,1] # [1,1,1]
solver=[0,1,0] # 0: off, 1: on, [SLSQP,IPOPT,LogMIP] # For the LogMIP solver there is no solving inside this program but an import of gamsdata, that was generated separately
sigma=[0.01,0.01,0.0001] # [0.01,0.01,0.0001]
random=0 # 0: fixed starting points, 1: random starting points (standard normal distribution)

cutdia=np.inf # np.inf # Maximal x-value to plot, if set np.inf it is adjusted automatically
tmin=10**(-15) # 0**(-15)
eps=10**(-6) # 10**(-6)

#############################################################################
# Setting indices, Loading Data etc.
#############################################################################

# Compute some helpful indices
nsol=solver[0]+solver[1]+solver[2] # Number of used solvers
nmainsol=solver[0]+solver[1]
nrs=nreg*(solver[0]+solver[1])+solver[2] # Number of regularization/solver combinations
k=nreg*solver[0] # Index shift for the IPOPT results
runs=1+(iter-1)*random # In case of randomness the number of iterations is stored in runs rather than in iter since, iter will now only be used to average out time
if random==1:
    iter=1

# Result.txt delete content and write upcoming results therein
with open("Results.txt", "w"):
    pass
with open("Results.txt", "a") as prntfile:
    print(80 * "=",file=prntfile)

# Load problem-data
problem_path = "data/Listshoch3/IPOPT notclose"
py_data = [f for f in os.listdir(problem_path)
     if os.path.isfile(os.path.join(problem_path, f)) and f.endswith(".py")]

# Minimal values of the approaches and overall
opt=[[] for l in range(nsol)] # Optimal values for each of the solvers
optappr=[[] for l in range(nrs)]
# Max Violations of the approaches
maxvio=np.zeros(len(py_data)*runs)
maxvioappr=[[] for l in range(nrs)]
# Solving times of the approaches and overall
times=[[] for l in range(nsol)] # Fastest solving times for each of the solvers
timesappr=[[] for l in range(nrs)]

# Count number of Problems and Files (Purely for convenience)
with open("Results.txt", "a") as prntfile:
    print(f"{len(py_data)} Problems",file=prntfile)

#############################################################################
# Solving
#############################################################################

# Execute problem-data
for pname in py_data:
    p_path = os.path.join(problem_path, pname)

    with open(p_path, "r", encoding="utf-8") as f:
        problem_code = f.read()
    exec(problem_code)

    # Make a list of all constraints
    constraints = np.append(globalconstraints, compconstraints)
    if isinstance(compconstraints, dict):
        comp = [compconstraints]
    else:
        comp = compconstraints

    for run in range(runs):
        # Reset measured time, optima and violations
        slvtm = np.zeros(nrs)
        fmin = np.full(nrs,np.inf)
        mvio = np.zeros(nrs)

        # If there is no given starting point chose the origin
        if seize!=0:
            y=np.zeros(seize)
        # Chose the starting point random if asked for
        if random == 1:
            np.random.seed(run)
            y = np.random.randn(len(y))
        # Load regularization / iterate over them
        for reg in enumerate(regul):
            i=reg[0]
            r=reg[1]
            # For all Approaches: Solve it n times (in order to average out the solving time)
            for j in range(iter):
                # (Re)set termination and starting values
                t=tnull[i]
                x0=y
                if solver[0] == 1:
                    start=time.process_time()
                    # solve all problems for the specific starting point
                    while True:
                        result = minimize(objective,x0,method='SLSQP',constraints= constraints)
                        x0=result.x
                        if vio(x0)<=eps:
                            break
                        t = sigma[i] * t
                        while all(c['fun'](x0) >= 0 for c in comp) and t>=tmin:
                            t=sigma[i] * t
                        if t<tmin:
                            break
                    # Add up time
                    end=time.process_time()
                    rntm = 1000 * (end - start)
                    slvtm[i] = slvtm[i] + rntm
                # Control feasibility (taking the values of the last iteration)
            if solver[0] == 1:
                if not (vio(x0)<=eps):
                    optappr[i]=np.append(optappr[i],np.inf)
                    slvtm[i] = np.inf
                else:
                    optappr[i]=np.append(optappr[i],result.fun)
                    fmin[i]=result.fun
                    slvtm[i] = slvtm[i]/iter
                # Save maxvio and time
                mvio[i]=vio(x0)
                maxvioappr[i]=np.append(maxvioappr[i],vio(x0))
                timesappr[i]=np.append(timesappr[i],slvtm[i])

            # Do it again for IPOPT
            for j in range(iter):
                # Reset termination and starting value
                t=tnull[i]
                x0=y
                if solver[1]==1:
                    start=time.process_time()
                    # Solve all problems for the specific starting point
                    while True:
                        result = cyipopt.minimize_ipopt(objective,x0,constraints= constraints)
                        x0=result.x
                        if vio(x0) <= eps:
                            break
                        t = sigma[i] * t
                        while all(c['fun'](x0) >= 0 for c in comp) and t>=tmin:
                            t = sigma[i] * t
                        if t < tmin:
                            break
                    # Add up time
                    end=time.process_time()
                    rntm = 1000 * (end - start)
                    slvtm[i + k] = slvtm[i + k] + rntm
            # Control feasibility (taking the values of the last iteration)
            if solver[1]==1:
                if not (vio(x0)<=eps):
                    optappr[i+k]=np.append(optappr[i+k],np.inf)
                    slvtm[i+k] = np.inf
                else:
                    optappr[i+k]=np.append(optappr[i+k],result.fun)
                    fmin[i+k]=result.fun
                    slvtm[i+k] = slvtm[i+k]/iter
                # Save maxvio and time
                mvio[i+k]=vio(x0)
                maxvioappr[i+k]=np.append(maxvioappr[i+k],vio(x0))
                timesappr[i+k]=np.append(timesappr[i+k],slvtm[i+k])

        # Add the gams-data
        if solver[2]==1:
            pname = pname.replace(".py", "")
            slvtm[-1] = np.inf
            mvio[-1] = gamsvio.get(pname,np.inf)
            if mvio[-1]<=eps:
                fmin[-1] = gamssol.get(pname,np.inf)
                slvtm[-1] = gamstime.get(pname,np.inf)
            optappr[-1] = np.append(optappr[-1], fmin[-1])
            maxvioappr[-1] = np.append(maxvioappr[-1], mvio[-1])
            timesappr[-1] = np.append(timesappr[-1], slvtm[-1])

        # Determine the overall best values and save it
        if nmainsol>=1:
            opt[0] = np.append(opt[0], np.min(fmin[:nreg]))
            times[0] = np.append(times[0], np.min(slvtm[:nreg]))
        if nmainsol==2:
            opt[1] = np.append(opt[1], np.min(fmin[nreg:2*nreg]))
            times[1] = np.append(times[1], np.min(slvtm[nreg:2*nreg]))
        if solver[2]==1:
            if nmainsol==2:
                opt[2] = np.append(opt[2], min([fmin[disj-1], fmin[nreg+disj-1], fmin[-1]]))
                times[2] = np.append(times[2], min([slvtm[disj -1], slvtm[nreg+disj-1], slvtm[-1]]))
            elif nmainsol==1:
                opt[1] = np.append(opt[1], min([fmin[disj -1], fmin[-1]]))
                times[1] = np.append(times[1], min([slvtm[disj -1], slvtm[-1]]))
            elif nmainsol==0:
                opt[0] = np.append(opt[0], fmin[-1])
                times[0] = np.append(times[0], slvtm[-1])

        # Print results
        with open("Results.txt", "a") as prntfile:
            print(80 * "=",file=prntfile)
            print(f"{pname.ljust(17)} {y}", file=prntfile)
            print(80 * "=",file=prntfile)
            if solver[0]==1:
                tags=np.append(["SLSQP            "], rname)
                tags = np.append(tags, ["solution"])
                if solver[2]==1:
                    tags = np.append(tags, ["LogMIP"])
                for col in tags:
                    print("{:12s}".format(col), end=" ", file=prntfile)
                print("",file=prntfile)
                print(80 * "=",file=prntfile)
                if solver[2]==1:
                    form1 = "{:12s}" + " ".join(["{:12.6g}"] * (nreg+1)) + " {:>12}"
                    form2 = "{:12s}" + " ".join(["{:12.4f}"] * (nreg)) + " {:>12}"+ " {:>12}"
                    form3 = "{:12s}" + " ".join(["{:12.6f}"] * (nreg)) + " {:>12}"+ " {:>12}"
                    values1= fmin[:nreg].tolist() + [solution,fmin[-1]]
                    values2= slvtm[:nreg].tolist() + ["",slvtm[-1]]
                    values3 = mvio[:nreg].tolist() + ["", mvio[-1]]
                else:
                    form1 = "{:12s}" + " ".join(["{:12.6g}"] * (nreg+1))
                    form2 = "{:12s}" + " ".join(["{:12.4f}"] * (nreg)) + " {:>12}"
                    form3 = "{:12s}" + " ".join(["{:12.6f}"] * (nreg)) + " {:>12}"
                    values1 = fmin[:nreg].tolist() + [solution]
                    values2 = slvtm[:nreg].tolist() + [""]
                    values3 = mvio[:nreg].tolist() + [""]
                print(form1.format("min f(x)", *values1), file=prntfile)
                print(form2.format("\u00F8 Time (ms)", *values2), file=prntfile)
                print(form3.format("Maxvio   ", *values3), file=prntfile)
                print(80 * "=", file=prntfile)
            if solver[1]==1:
                tags = np.append(["IPOPT            "], rname)
                tags = np.append(tags, ["solution"])
                if solver[2] == 1:
                    tags = np.append(tags, ["LogMIP"])
                for col in tags:
                    print("{:12s}".format(col), end=" ",file=prntfile)
                print("",file=prntfile)
                print(80 * "=",file=prntfile)
                if solver[2]==1:
                    form1 = "{:12s}" + " ".join(["{:12.6g}"] * (nreg+1)) + " {:>12}"
                    form2 = "{:12s}" + " ".join(["{:12.4f}"] * (nreg)) + " {:>12}"+ " {:>12}"
                    form3 = "{:12s}" + " ".join(["{:12.6f}"] * (nreg)) + " {:>12}"+ " {:>12}"
                    values1= fmin[k:k+nreg].tolist() + [solution,fmin[-1]]
                    values2= slvtm[k:k+nreg].tolist() + ["",slvtm[-1]]
                    values3 = mvio[k:k+nreg].tolist() + ["", mvio[-1]]
                else:
                    form1 = "{:12s}" + " ".join(["{:12.6g}"] * (nreg+1))
                    form2 = "{:12s}" + " ".join(["{:12.4f}"] * (nreg)) + " {:>12}"
                    form3 = "{:12s}" + " ".join(["{:12.6f}"] * (nreg)) + " {:>12}"
                    values1 = fmin[k:k+nreg].tolist() + [solution]
                    values2 = slvtm[k:k+nreg].tolist() + [""]
                    values3 = mvio[k:k+nreg].tolist() + [""]
                print(form1.format("min f(x)", *values1), file=prntfile)
                print(form2.format("\u00F8 Time (ms)", *values2), file=prntfile)
                print(form3.format("Maxvio   ", *values3), file=prntfile)
                print(80 * "=", file=prntfile)

#############################################################################
# Visualizing
#############################################################################

if solver[0]==1:
    makeplot("rel", optappr[:nreg], opt[0],nreg,rlabel,["Normalized relative error","SLSQP (Iterates not close to the re-entering corner)","SLSQPfxrel"],cutdia)
    makeplot("abs", optappr[:nreg], opt[0],nreg,rlabel,["Absolute error","SLSQP (Iterates not close to the re-entering corner)","SLSQPfxabs"],cutdia)
    makeplot("rel", timesappr[:nreg], times[0],nreg,rlabel,["Relative computational time","SLSQP (Iterates not close to the re-entering corner)","SLSQPtime"],cutdia)
    makeplot("abs", maxvioappr[:nreg], maxvio,nreg,rlabel,["Maximum constraint violation","SLSQP (Iterates not close to the re-entering corner)","SLSQPmvio"],cutdia)
if solver[1]==1:
    makeplot("rel", optappr[k:k+nreg], opt[solver[0]],nreg,rlabel,["Normalized relative error","IPOPT (Iterates not close to the re-entering corner)","IPOPTfxrel"],cutdia)
    makeplot("abs", optappr[k:k+nreg], opt[solver[0]],nreg,rlabel,["Absolute error","IPOPT (Iterates not close to the re-entering corner)","IPOPTfxabs"],cutdia)
    makeplot("rel", timesappr[k:k+nreg], times[solver[0]],nreg,rlabel,["Relative computational time","IPOPT (Iterates not close to the re-entering corner)","IPOPTtime"],cutdia)
    makeplot("abs", maxvioappr[k:k+nreg], maxvio,nreg,rlabel,["Maximum constraint violation","IPOPT (Iterates not close to the re-entering corner)","IPOPTmvio"],cutdia)
if solver[2]==1:
    if nmainsol==0:
        makeplot("rel", [optappr[-1]], opt[nmainsol],1,["LogMIP"],["Normalized relative error","Solver comparison for D(t)","DISJfxrel"],cutdia)
        makeplot("abs", [optappr[-1]], opt[nmainsol],1,["LogMIP"],["Absolute error","Solver comparison for D(t)","DISJfxabs"],cutdia)
        makeplot("rel", [timesappr[-1]], times[nmainsol],1,["LogMIP"],["Relative computational time","Solver comparison for D(t)","DISJtime"],cutdia)
        makeplot("abs", [maxvioappr[-1]], maxvio,1,["LogMIP"],["Maximum constraint violation","Solver comparison for D(t)","DISJmvio"],cutdia)
    elif nmainsol==1:
        if solver[0]==1:
            makeplot("rel", [optappr[disj-1],optappr[-1]], opt[nmainsol],2,["SLSQP","LogMIP"],["Normalized relative error","Solver comparison for D(t)","DISJfxrel"],cutdia)
            makeplot("abs", [optappr[disj-1],optappr[-1]], opt[nmainsol],2,["SLSQP","LogMIP"],["Absolute error","Solver comparison for D(t)","DISJfxabs"],cutdia)
            makeplot("rel", [timesappr[disj-1],timesappr[-1]], times[nmainsol],2,["SLSQP","LogMIP"],["Relative computational time","Solver comparison for D(t)","DISJtime"],cutdia)
            makeplot("abs", [maxvioappr[disj-1],maxvioappr[-1]], maxvio,2,["SLSQP","LogMIP"],["Maximum constraint violation","Solver comparison for D(t)","DISJmvio"],cutdia)
        else:
            makeplot("rel", [optappr[disj-1],optappr[-1]], opt[nmainsol],2,["IPOPT","LogMIP"],["Normalized relative error","Solver comparison for D(t)","DISJfxrel"],cutdia)
            makeplot("abs", [optappr[disj-1],optappr[-1]], opt[nmainsol],2,["IPOPT","LogMIP"],["Absolute error","Solver comparison for D(t)","DISJfxabs"],cutdia)
            makeplot("rel", [timesappr[disj-1],timesappr[-1]], times[nmainsol],2,["IPOPT","LogMIP"],["Relative computational time","Solver comparison for D(t)","DISJtime"],cutdia)
            makeplot("abs", [maxvioappr[disj-1],maxvioappr[-1]], maxvio,2,["IPOPT","LogMIP"],["Maximum constraint violation","Solver comparison for D(t)","DISJmvio"],cutdia)
    else:
        makeplot("rel", [optappr[disj-1],optappr[nreg+disj-1],optappr[-1]], opt[nmainsol],3,["SLSQP","IPOPT","LogMIP"],["Normalized relative error","Solver comparison for D(t)","DISJfxrel"],cutdia)
        makeplot("abs", [optappr[disj-1],optappr[nreg+disj-1],optappr[-1]], opt[nmainsol],3,["SLSQP","IPOPT","LogMIP"],["Absolute error","Solver comparison for D(t)","DISJfxabs"],cutdia)
        makeplot("rel", [timesappr[disj-1],timesappr[nreg+disj-1],timesappr[-1]], times[nmainsol],3,["SLSQP","IPOPT","LogMIP"],["Relative computational time","Solver comparison for D(t)","DISJtime"],cutdia)
        makeplot("abs", [maxvioappr[disj-1],maxvioappr[nreg+disj-1],maxvioappr[-1]], maxvio,3,["SLSQP","IPOPT","LogMIP"],["Maximum constraint violation","Solver comparison for D(t)","DISJmvio"],cutdia)