Variable Z;
POSITIVE VARIABLES X1, X2, Y1, Y2, Y3, S1, S2, S3, S4, S5, S6, L1, L2, L3, L4, L5, L6;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, EQUAT14, EQUAT15, EQUAT16, EQUAT17,
EQUAT18, EQUAT19, EQUAT20, EQUAT21, OBJECTIVE;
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
EQUAT13.. -Y1+Y2+Y3+S1=E=1;
EQUAT14.. 2*X1-Y1+2*Y2-0.5*Y3+S2=E=1;
EQUAT15.. 2*X2+2*Y1-Y2-0.5*Y3+S3=E=1;
EQUAT16.. -Y1+S4=E=0;
EQUAT17.. -Y2+S5=E=0;
EQUAT18.. -Y3+S6=E=0;
EQUAT19.. -L1-L2+2*L3-L4=E=-1;
EQUAT20.. L1+2*L2-L3-L5=E=-1;
EQUAT21.. L1-0.5*L2-0.5*L3-L6=E=-2;
OBJECTIVE.. Z=E=-8*X1-4*X2+4*Y1-40*Y2+4*Y3;
X1.L=0;
X2.L=0;
Y1.L=0;
Y2.L=0;
Y3.L=0;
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
MODEL Ex917 /ALL/;
SOLVE Ex917 USING EMP MINIMIZING Z;
V=max(abs(-Y1.L+Y2.L+Y3.L+S1.L-1),abs(2*X1.L-Y1.L+2*Y2.L-0.5*Y3.L+S2.L-1),abs(2*X2.L+2*Y1.L-Y2.L-0.5*Y3.L+S3.L-1),
abs(-Y1.L+S4.L),abs(-Y2.L+S5.L),abs(-Y3.L+S6.L),
abs(-L1.L-L2.L+2*L3.L-L4.L+1),abs(L1.L+2*L2.L-L3.L-L5.L+1),abs(L1.L-0.5*L2.L-0.5*L3.L-L6.L+2),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)),abs(min(S3.L,L3.L)),abs(min(S4.L,L4.L)),abs(min(S5.L,L5.L)),abs(min(S6.L,L6.L)));
T=Ex917.resusd*1000;
FILE results /Ex917results.txt/;
PUT results;

PUT "Ex917:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, Y1.L, Y2.L, Y3.L, S1.L, S2.L, S3.L, S4.L, S5.L, S6.L, L1.L, L2.L, L3.L, L4.L, L5.L, L6.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;