Variable Z;
POSITIVE VARIABLES X1, X2, Y1, Y2, S1, S2, S3, S4, S5, S6, L1, L2, L3, L4, L5, L6;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, EQUAT14, EQUAT15, EQUAT16, EQUAT17,
EQUAT18, OBJECTIVE;
EQUAT1.. 10**(-15)-S1=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-S2=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. 10**(-15)-S3=G=0;
EQUAT6.. 10**(-15)-L3=G=0;
EQUAT7.. 10**(-15)-S4=G=0;
EQUAT8.. 10**(-15)-L4=G=0;
EQUAT9.. 10**(-15)-S5=G=0;
EQUAT10.. 10**(-15)-L5=G=0;
EQUAT11.. 10**(-15)-S6=G=0;
EQUAT12.. 10**(-15)-L6=G=0;
EQUAT13.. 0.5-Y1+S1=E=0;
EQUAT14.. 0.5-Y2+S2=E=0;
EQUAT15.. Y1-1.5+S3=E=0;
EQUAT16.. Y2-1.5+S4=E=0;
EQUAT17.. 2*(Y1-X1)-L1+L3=E=0;
EQUAT18.. 2*(Y2-X2)-L2+L4=E=0;
OBJECTIVE.. Z=E=X1*X1-2*X1+X2*X2-2*X2+Y1*Y1+Y2*Y2;
X1.L=0;
X2.L=0;
Y1.L=0;
Y2.L=0;
S1.L=0;
S2.L=0;
S3.L=0;
S4.L=0;
S5.L=0;
S6.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
L4.L=0;
L5.L=0;
L6.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
disjunction * EQUAT7 else EQUAT8
disjunction * EQUAT9 else EQUAT10
disjunction * EQUAT10 else EQUAT12
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ex926 /ALL/;
SOLVE Ex926 USING EMP MINIMIZING Z;
V=max(abs(0.5-Y1.L+S1.L),abs(0.5-Y2.L+S2.L),abs(Y1.L-1.5+S3.L),abs(Y2.L-1.5+S4.L), abs(2*(Y1.L-X1.L)-L1.L+L3.L),abs(2*(Y2.L-X2.L)-L2.L+L4.L),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)),abs(min(S3.L,L3.L)),abs(min(S4.L,L4.L)),abs(min(S5.L,L5.L)),abs(min(S6.L,L6.L)));
T=Ex926.resusd*1000;
FILE results /Ex926results.txt/;
PUT results;

PUT "Ex926:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, Y1.L, Y2.L, S1.L, S2.L, S3.L, S4.L, S5.L, S6.L, L1.L, L2.L, L3.L, L4.L, L5.L, L6.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;