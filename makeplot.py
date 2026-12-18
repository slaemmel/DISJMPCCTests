import numpy as np
import matplotlib.pyplot as plt

linestyles = ["-", "--", ":", "-."] #["-", "--", ":", "-."]

# Compute relative Performance ratios and sort them
def perform(sol, bestsol,style, label,xmax):
    ratio = np.zeros_like(sol, dtype=float)
    mask = (bestsol != 0) & (~np.isinf(bestsol))
    # Compute Normalized Performance for Optima not in {0,inf}
    ratio[mask] = (sol[mask] - bestsol[mask]) / np.abs(bestsol[mask])
    # Divide by the machine epsilon if the Optima is 0 (and set the ratio to inf in case of the Optima beeing inf)
    ratio[~mask & (~np.isinf(bestsol))] = sol[~mask & (~np.isinf(bestsol))] / np.finfo(float).eps
    ratio[~mask & (np.isinf(bestsol))] = np.inf
    # Sort the ratios
    sortedind = np.argsort(ratio)
    sortedratio = ratio[sortedind]
    y_val = (np.arange(len(sortedratio)) + 1) / len(sortedratio)
    # Get rid of infinite values
    sortedratio=sortedratio[np.isfinite(sortedratio)]
    y_val=y_val[:len(sortedratio)]
    #Add point (purely visual)
    sortedratio = np.append(sortedratio, xmax)
    y_val = np.append(y_val, y_val[-1])
    plt.step(sortedratio, y_val,linestyle=style, where='post', label=label)

def getxmax(sol, bestsol):
    ratio = np.zeros_like(sol, dtype=float)
    mask = (bestsol != 0) & (~np.isinf(bestsol))
    # Compute Normalized Perfomance for Optima not equal to 0
    ratio[mask] = (sol[mask] - bestsol[mask]) / np.abs(bestsol[mask])
    # Divide by the machine epsilon else
    ratio[~mask & (~np.isinf(bestsol))] = (sol[~mask & (~np.isinf(bestsol))] - bestsol[~mask & (~np.isinf(bestsol))]) / np.finfo(float).eps
    ratio=ratio[np.isfinite(ratio)]
    return np.max(ratio)

# Compute absolute Performance ratios and sort them
def performabs(sol, bestsol,style, label,xmax):
    ratio = np.zeros_like(sol, dtype=float)
    mask =(~np.isinf(bestsol))
    # Compute Normalized Performance for Optima not inf
    ratio[mask] = (sol[mask] - bestsol[mask])
    # set it to inf in case Optima is inf
    ratio[~mask] = np.inf
    # Sort the ratios
    sortedind = np.argsort(ratio)
    sortedratio = ratio[sortedind]
    y_val = (np.arange(len(sortedratio)) + 1) / len(sortedratio)
    # Get rid of infinite values
    sortedratio=sortedratio[np.isfinite(sortedratio)]
    y_val=y_val[:len(sortedratio)]
    #Add point (purely visual)
    sortedratio = np.append(sortedratio, xmax)
    y_val = np.append(y_val, y_val[-1])
    plt.step(sortedratio, y_val,linestyle=style, where='post', label=label)

def getxmaxabs(sol, bestsol):
    ratio = np.zeros_like(sol, dtype=float)
    mask =(~np.isinf(bestsol))
    # Compute Normalized Performance for Optima not inf
    ratio[mask] = (sol[mask] - bestsol[mask])
    # set it to inf in case Optima is inf
    ratio[~mask] = np.inf
    ratio=ratio[np.isfinite(ratio)]
    return np.max(ratio)

def makeplot(type, sol, bestsol, number,label1, label2,xcut):
    if type=="rel":
        xmax=10*max(getxmax(s, bestsol) for s in sol[:number])
    else:
        xmax=10*max(getxmaxabs(s, bestsol) for s in sol[:number])
    xmax = min(xmax, xcut)
    plt.figure(figsize=(10, 6))
    if type=="rel":
        for i in range(number):
            perform(sol[i],bestsol,linestyles[i % len(linestyles)], f"{label1[i]}", xmax)
    else:
        for i in range(number):
            performabs(sol[i],bestsol,linestyles[i % len(linestyles)], f"{label1[i]}", xmax)
    # Label axis
    plt.xlabel(f"{label2[0]}")
    plt.ylabel("Proportion of problems")
    plt.title(f"{label2[1]}")
    plt.legend(loc='lower right')
    # Scale axis
    plt.xscale("log", base=10)
    plt.xlim(np.finfo(float).eps, xmax)
    plt.ylim(0, 1.1)
    # Save the plot
    pltname = f"{label2[2]}.pdf"
    plt.savefig(pltname, format="pdf", bbox_inches="tight")