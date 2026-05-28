import numpy as np
import matplotlib.pyplot as plt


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

def makeplot(type, sol, bestsol, label):
    if type=="rel":
        xmax=10*max(getxmax(sol[0], bestsol),getxmax(sol[1], bestsol),getxmax(sol[2], bestsol))
    else:
        xmax=10*max(getxmaxabs(sol[0], bestsol),getxmaxabs(sol[1], bestsol),getxmaxabs(sol[2], bestsol))
    plt.figure(figsize=(10, 6))
    if type=="rel":
        perform(sol[0], bestsol,"-", f"{label[0]}",xmax)
        perform(sol[1], bestsol,"--", f"{label[1]}",xmax)
        perform(sol[2], bestsol,":", f"{label[2]}",xmax)
    else:
        performabs(sol[0], bestsol,"-", f"{label[0]}",xmax)
        performabs(sol[1], bestsol,"--", f"{label[1]}",xmax)
        performabs(sol[2], bestsol,":", f"{label[2]}",xmax)
    # Label axis
    plt.xlabel(f"{label[3]}")
    plt.ylabel("Proportion of problems")
    plt.title(f"{label[4]}")
    plt.legend(loc='lower right')
    # Scale axis
    plt.xscale("log", base=10)
    plt.xlim(np.finfo(float).eps, xmax)
    plt.ylim(0, 1.1)
    # Save the plot
    pltname = f"{label[5]}.pdf"
    plt.savefig(pltname, format="pdf", bbox_inches="tight")