Variables X2, X3, Z;
POSITIVE VARIABLE X1;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7, EQUAT8, EQUAT9, EQUAT10, EQUAT11, OBJECTIVE;
EQUAT1.. 10**(-15)-X1=G=0;
EQUAT2.. 10**(-15)-(X3-2*X2)=G=0;
EQUAT3.. 10**(-15)-(X1+X2)=G=0;
EQUAT4.. 10**(-15)-(2-X3)=G=0;
EQUAT5.. 10**(-15)-(X3-1)=G=0;
EQUAT6.. 10**(-15)-(X1-X2+X3)=G=0;
EQUAT7.. X3-2*X2=G=0;
EQUAT8.. X1+X2=G=0;
EQUAT9.. 2-X3=G=0;
EQUAT10.. X3-1=G=0;
EQUAT11.. X1-X2+X3=G=0;
OBJECTIVE.. Z=E=-X1-X2+2*x1*x2+power(X3,2);
X1.L=0;
X2.L=0;
X3.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL OurEx2 /ALL/;
SOLVE OurEx2 USING EMP MINIMIZING Z;
V=max(abs(min(X1.L,X3.L-2*X2.L)),abs(min(X1.L+X2.L,2-X3.L)),abs(min(X3.L-1,X1.L-X2.L+X3.L)));
T=OurEx2.resusd*1000;
FILE results /OurEx2results.txt/;
PUT results;

PUT "OurEx2:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, X3.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;