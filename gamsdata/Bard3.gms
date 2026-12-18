Variable Z;
POSITIVE VARIABLES X1, X2, Y1, Y2, L1, L2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, OBJECTIVE;
EQUAT1.. X1**2+2*X2=L=4;
EQUAT2.. 2*Y1+L1*2-L2*3=E=0;
EQUAT3.. -5-L1+L2*4=E=0;
EQUAT4.. 10**(-15)-(X1**2-2*X1+X2**2-2*Y1+Y2+3)=G=0;
EQUAT5.. 10**(-15)-L1=G=0;
EQUAT6.. 10**(-15)-(X2+3*Y1-4*Y2-4)=G=0;
EQUAT7.. 10**(-15)-L2=G=0;
EQUAT8.. (X1**2-2*X1+X2**2-2*Y1+Y2+3)=G=0;
EQUAT9.. (X2+3*Y1-4*Y2-4)=G=0;
OBJECTIVE.. Z=E=-X1**2-3*X2-4*Y1+Y2**2;
X1.l=0;
X2.l=0;
Y1.l=0;
Y2.l=0;
L1.l=0;
L2.l=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used
disjunction * EQUAT4 else EQUAT5 
disjunction * EQUAT6 else EQUAT7
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Bard3 /ALL/;
SOLVE Bard3 USING EMP MINIMIZING Z;
V=max(-min(0,X1.L),-min(0,X2.L),-min(0,Y1.L),-min(0,Y2.L),-min(0,4-(X1.L**2+2*X2.L)),abs(2*Y1.L+L1.L*2-L2.L*3),abs(-5-L1.L+L2.L*4),
abs(min(X1.L**2-2*X1.L+X2.L**2-2*Y1.L+Y2.L+3,L1.L)),abs(min(X2.L+3*Y1.L-4*Y2.L-4,L2.L)));
T=Bard3.resusd*1000;
FILE results /Bard3results.txt/;
PUT results;

PUT "Bard3:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;
PUT " ms";
PUT /;

PUT X1.L, X2.L, Y1.L, Y2.L, L1.L, L2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;