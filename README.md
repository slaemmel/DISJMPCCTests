# Disjunctive MPCC solver
Implementation of the numerical analysis done in "Solving mathematical programs with complementarity constraints by disjunctive regularizations" (Lämmel and Shikhman, 2026)

The implementation of the MPCC instances "Our Ex.1"-"Our Ex.7" is based on the aforementioned paper, while the remaining instances are based on 
[[1]](#1).

Noteworthy, Our Ex.3 coincides with kth1 from the MacMPEC database, except for the starting point.
The MPCC described in Our Ex.7 was originally published in [[2]](#1).
 


To cite the content, please refer to the paper as well:
```
@article{laemmel:2026disj,
  author =        {Lämmel, Sebastian and Shikhman, Vladimir },
  publisher =     {},
  title =         {{Solving mathematical programs with complementarity constraints by disjunctive regularizations}},
  year =          {2026},
  pages =         {1-30}
  doi =           {https://arxiv.org/abs/2605.29757},
  note =          {preprint},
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
