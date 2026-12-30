"""LEGO-världskartan: färgnumret per kloss."""
import base64
import zlib

import numpy as np

DATA = """
c-q}u36kTs4kZXszW<HCgq@otyOK%GXH9x>Tk^yH0Ez+ldR1TWr`GFFtG_L~^xqa?R$Kii7OdpySK)tqbl(Uupk9d?zg_oUK*p6Eh?r$s0sO|I
TesaP@r_jw>00ev=Qq?}&-M9y=z6JLFXB>Bzxm~BsmC|Ymmwo&$nxuFu`aR3yC7!M+^+ZUTsZMUQdD0#?|S{Kj$U-W6ac%sf=K=imfu8JSPJvf
-}-m#^{<xy&WZfPE>nMJmkoTk0^`3d(7%U9^rC9WGQ3hVE>_MI-`k|Sk$*iklRX4GKQj0!{2t-s(@O7phc(^3m%x5M6OhY**gHRN3_7_)#SMH;
Z<5Ha6+iU|I~~Y1x=3BH9rLBEe7Wn0e+bfyU+zz#ijCH(M{$XK{fJo}ew+M(l5;TN%Q^T0$&-3Nq;wgY(x}Ogtxb6o6~70G-SWv*TED1&2`zmq
DpnYV4XJxKu|TairYEBFPp;bwegy4#59$kusA}aYH|jUM0_ivmbN9E-{T*#P6m^(@C?y2`7V19n(@kWFL6;8G?);~b=23h72w0a?6!=9K>?kxy
;P<2~ZR-Ie)oq?pZT*1X<!Je3MN0%7H&gAh(^9sBxmz2og_Q=L084H~eURPbUkjl63)2f->&wga5lnK;W0S?ggTg0L1XNW;pX|-U_V8&=jp5(}
f=nT?qniGqM$uD3JulZg5T!~GLFBp@mR!}Okm$6<%`^TR<tMc?DrIcVO5xXvk@eF~#O`y*l5AwI5FbQ1lXW$N5{`AEC$EAj33bVTFn+c@cSA)z
s1(7@@Le!V+ASoYRDxQEf0CfE`k#q`Bx%buZEzgJ&(50g3*hus1<>!VMs>x*1&FF>lAJ<@03~;e5$FwFqeLTq5#mUyKJ4pZzRO`wO^aeJx2uZ`
3<KzW-6~D%t*NCGfE5E)rLEjh+Zn-p)bTTP!LOG!v+`T`fnRNTL``X)`i96i^^0wxii?oAxOo8%35n)pbGXs9gf;!7^1PA&WLj}sG87UK*q~7O
OUV*2evRSNd#*^PlzxFPt~u-EP(3=I<v(M)+!<fNj}V4BMU$wKv>2-~=V1xINQ?wQ3r?oo#0k+dQ4ZY8%ttH<Z)9a6lrI)bK*=E`hoYqmwWViX
$!Ik^6!5x~jc~q36`2C@?I;rpnq0<zXj-E+AD8de`Kc*U3VuyK=Z8a1SoTAXFksiOK68Q#aaT_h{v+y)i@@;N2e~F<!Vmrp?kx}kNdA=1JHJ}C
nWM(<eBt9S#IDAHk`;d5`<M&u5gDjiv1gYH_W}P71?~mN8K_y!yzV-Q-^2I%!3hv!9w&TsN}7G38P_-cv)JoW^%%!ay^oZ=IpK5{XZ2h86EKwW
EIU)<*C>;#p0g?bxbRX})GdH-Vi*Xmf~EF(fj?Z*_3Rm>YopDSk@9IE569SGJvzz_{;I}qs2QL0F!Yg=@1Xdxt42;V$&|s#?a&(|(ZoGbLx;6>
ga5{j#DmxqjA=>(IpSYPtt3NIOLGBQ6#=fAMr4Yy);!u>%@qd!M#<#?|CzsKhG7E*v|H{j3g$r+iP5?U5kTs9;y^L&NgP@#JUrpwN#TW<D~@#w
SnmW-=OG%(k_SUYk0w$FMRJ!nN3u?1O8Vb;QBWb#KNpiLC*7N@O3XBx@QWQ&K<K-rsuQP5O1ZO(t4-X(*1r-VlMlW=NmEQNho!G$(xVQvAT=Z$
+9H7U2_md=B^|e9GGgWGRoYpx=~C3BMsvi`H{M^h50CyQH&iGB9O{wRe^L{Svg)9elShFq{<r9r8y6iW<#uuF|I(aOlp{(6jqx7T5%s3<IjG4v
2jGqV_XdC!E4~Ebi9z)y7gE{kOdvUhq_Q4UPjco1gy`5#)JH?;XMs{9lbimi{b6~`Ro$MPl_2=N%WTI0-)L##8Z3};3{I;}n`p$XhQG$nxzy&*
+D@(f2t5DuNVV6$anIH@Kd9~ljGwz|81cgwx-ZaA6!LIq+(}s3pjzWg6cgmYf4P5h)C)A4J!?z^uG)pU&ccoe4Fsm#?0_?=lWw-HB+!V*7?!lD
2AuAmr#L*#EI#@&0hp=a5WN7qTKnWX0Uvax;d3R|421Dc%cIO7C=#d*0tj;pl?Pz#{uaoCRwcML$uE8M?)e0RuYBwJN)%DhcQ8?o@i_Y4gob7?
9xvdo+xiwZlJ*oOrb_FeOFkA;w8ira4BsZ9C=U!sf9R8+kxJ9iH73%3mS{DT$4Y6J@e0YDSq2XfGlIG=K9daHOg6?^^S0h_M+cXhP=+t<BXrco
yB>W`C8k>yWti;xd%zE1%D4%HipxP@Cqj<rjGxDNXu9-KqszcQ`rMjl%`yq#{F<IKs<7pDX4|a*%Ry#K(bnk)(i~MfVs`}_)<K#Er~o#Y<UmQg
*Jgm8!cVREOyF`2&i*5tX}t9ct6Ok6&f}d<{i3LvV_Akro|y%|P+Clw#y}fdf$@>4%%*GX2s7I?vb@y4WuP?Aj~Sx?TzfKNa(Q(ppA?V4GZkJr
PdDHJip^xshKg(54JG_K$JTsxi{I*azoU;iKj%W$<A>EqHrcHjers~sE!N$f4pMXdMWF`LLEPf^ZUU{E$(|9E6@`bgaP|Se4n_|f5X4s1G)+wS
k6!;wavVSG`F!j{>Heq({8%u@DcTBul%#^nE^Uw|_&W{~N(uLop@LMWQp%78XG3tYiH8<ylEBOAsw0MbAG)r$y(zR|ah{!L&pc65qCQMCPw`i&
1V-Ig+rgoj1|=v=w_i5^{g4)IL%^n^b#VHm|JpTQQV^nA0xa-Dsd-*4PduP+^g|fnZTC1hT-6Y;;d<@I(MgS+1IaXBso9jebFV7{Y;#X+(z{kG
z$$(Hs{Kk{fz8LT7p)lxP)?th0ebv^Z6Kggdqe-IBUIbVAd-y}oyJQpsw>I&z=O7+?<a{*EX#@yw6gnfL0DLPpaC^CKDv{1X{<nOQ>}+?UV%4U
S~39nUi>)_kyfuP>aXT(@-3~gf=0#kZ?*wNJ~Q$M+FIa;-Q*S?JV=(0T*)UY{r-zayk-&|W6@>s6@Rg$RU;)<@lAj1LRg~C&*~okJ$p|0TgRN0
PA)1V&sz>H617b1(G8|Ehr9#Wh6hws|MxwNQ}dfnn49oS{7oNW+PpI<RO8ZJ@d@O*a%S3U4}Hb+Hd596>7^g1Se$-rYb#UXo`K{LcJ4UF-PUL_
R4M)>MKI`iZ0Z*K4gTs+U)CEt^<#mOn%+KHl|_agiIC962q@i1f$bO+)~Qq(5cxAjC0wS!9gtuvW3FA-m|^8jRC`A3F$l_(K}DfgLd;JQELmR~
ekgty#I%#}4?~zG7xn%O^udH$Z#IJ#4`sx&O<argi4fTG?ghKl6g1tm&Ie%zI7mU>VoC=O!CPngsqSy0&&hw4;`@ReL#SQs^a&uBMW!UNwfZ*s
q{_hfSJzMcdk!z#6YNG}w`?o=e4p%y_RS;V9r}ogYocIJzP+N}uzkz@*|d(0B(`iB^kEx%Bf*t^2!~Tb+mt)+yFr?U-yh}k9jP4DVE8wCj@?68
{WEP5znBkotlFIE3>f&hJhSZ_4dq7v-EANqhJ#`3bMK4Rd#1B$Ho32LH-ew?PnRHj&a?6UF)!E1+~wwNyG$sAU^*Ju!yL9tU^A?=7@pB@rkK0U
>@?utChv*gl{w**cTc+XewsIB->MR(ecM{!0a<L2*@2h4jkaM&In4L^JZ>GR>yXM;)q9!`bijQY{7hz_&X&TPwkdUAshDgW{UM-p{#+@&uU=oC
klh!Cx~<nG$T>Vj^x~-N3S-`-o;GxTJb~OxP&%&ouJ;8y8L~L(`{=-a{bvo2kCI*A>Fp8Wm$n_%bsiji6L%FB2XebZlbe&E^P17uUk}88u49k1
KQTS(H0yRau=@FSJ)G2j<(9NKFqltlzDM&t{{1I+$Z37hH-6k5O8)%Ii#8t&-+aEFzy9OkKcCN5ZS_ZU|3U0ayMMm;X!`uOi~QjIAJo`CEWzjR
UZ(*0|9(J!r%3eI+u{FU{SW%jr|$
"""


def kart():
    return np.frombuffer(zlib.decompress(base64.b85decode("".join(DATA.split()))), "u1").reshape(96, 192)
