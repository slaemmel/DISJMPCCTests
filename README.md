# Disjunctive MPCC solver
Implementation of the numerical tests done in "Solving mathematical programs with complementarity constraints by disjunctive regularizations" (Lämmel and Shikhman, 2026)

The implementation of the MPCC instances "Our Ex.1"-"Our Ex.7" is based on the aforementioned paper, while the remaining instances as well as their stated solutions are based on 
[[1]](#1).

Noteworthy, Our Ex.3 coincides with kth1 from the MacMPEC database, except for the starting point.
The MPCC described in Our Ex.7 was originally published in [[2]](#1).

 
To cite or use the content, please refer to the paper as well:
```
@misc{lämmel2026solvingmathematicalprogramscomplementarity,
      title={Solving mathematical programs with complementarity constraints by disjunctive regularizations}, 
      author={Sebastian Lämmel and Vladimir Shikhman},
      year={2026},
      eprint={2605.29757},
      archivePrefix={arXiv},
      primaryClass={math.OC},
      url={https://arxiv.org/abs/2605.29757}, 
}
```

## References
<a id="1">[1]</a> 
Leyffer, S. (2015).
MacMPEC: AMPL collection of MPECs. http://wiki.mcs.anl.gov/leyffer/index.php/MacMPEC.

<a id="2">[2]</a> 
Kanzow, C. and Schwartz, A. (2015).
The price of inexactness: Convergence properties of relaxation methods for mathematical programs with complementarity constraints revisited. 
Mathematics of Operations Research, 40(2):253-275. 
