# Steady-state exterior surface energy balance for a roof sheet over insulation (inward loss neglected; compact roof U~0.1-0.15).
# alpha*G = hc*(Ts-Ta) + eps*sigma*(Ts^4 - Tsky^4) ; illustrative estimate only
sig=5.67e-8
def solve(alpha,eps,G,Ta,dsky,hc):
    Tsky=Ta+273.15-dsky; lo,hi=200.0,400.0
    for _ in range(100):
        Ts=(lo+hi)/2
        f=alpha*G-hc*(Ts-Ta-273.15)-eps*sig*(Ts**4-Tsky**4)
        if f>0: lo=Ts
        else: hi=Ts
    return Ts-273.15
cases={"new ZM/galv (a0.60,e0.10)":(0.60,0.10),"weathered ZM est (a0.75,e0.25)":(0.75,0.25),"dark painted (a0.90,e0.88)":(0.90,0.88),"light painted (a0.40,e0.85)":(0.40,0.85)}
print("DAY: G=800 W/m2 on SE slope, Ta=20C, sky depression 20K")
for hc in (8,15,25):
    print(" hc=",hc, {k:round(solve(a,e,800,20,20,hc),1) for k,(a,e) in cases.items()})
print("NIGHT clear sky: G=0, Ta=5C, sky depression 25K (clear) ; result = Ts-Ta undercooling")
for hc in (3,8,15):
    print(" hc=",hc, {k:round(solve(a,e,0,5,25,hc)-5,1) for k,(a,e) in cases.items()})
