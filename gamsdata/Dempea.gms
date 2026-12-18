Variable Z;
POSITIVE VARIABLES W;
VARIABLES X, Y;
PARAMETER T, V;
EQUATIONS EQUAT1, EQUAT2, EQUAT3, EQUAT4, OBJECTIVE;
EQUAT1.. 2*Y-3+2*Y*W=E=0;
EQUAT2.. 10**(-15)-(X-power(Y,2))=G=0;
EQUAT3.. 10**(-15)-W=G=0;
EQUAT4.. power(Y,2)-X=L=0;
OBJECTIVE.. Z=E=power((X-3.5),2)+power((Y+4),2);
X.L=1;
Y.L=1;
W.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT2 else EQUAT3
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Dempea /ALL/;
SOLVE Dempea USING EMP MINIMIZING Z;
V=max(abs(2*Y.L-3+2*Y.L*W.L),abs(min(X.L-power(Y.L,2),W.L)));
T=Dempea.resusd*1000;
FILE results /Dempearesults.txt/;
PUT results;

PUT "Dempea:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;
PUT " ms";
PUT /;

PUT X.L, Y.L, W.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;