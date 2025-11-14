# ask from user that either the circuit is parallel or series
# for parall source free RLC circuit
# ----> ask user to enter the values of capacitor, inductor, and resistance
# ----> ask user for vc(0) = ?volts
# ----> ask user to enter Il(0) = ?ampers

# case # 1
# then calculate the α,ω  
# check if α > ω ===> over damped response
# vc(t)=A1​es1​t+A2​es2​t
# calculate s1 and s2
# for dertermining the value of A1 and A2
# now find vc(0) = ? in vc(t)=A1​es1​t+A2​es2​t

# then find dvc(t)/dt| t=0 in( first find derivative and then put t=0) in vc(t)=A1​es1​t+A2​es2​t
# apply KCL in order to find dvc(t)/dt|t=0
# put dvc(t)/dt|t=0 in  vc(t)=A1​es1​t+A2​es2​t 
# solve two equations simultaneously for A1 and A2
# finally put A1 and A2 in vc(t)=A1​es1​t+A2​es2​t that will answer for total response of the circuit



# case # 2
# then calculate the α, ω 
# check if α < ω ===> under damped response
# v(t)=e−αt(A1 ​cosωd​t + A2 ​sinωd​t)

# case # 3
# then calculate the α, ω 
# check if α = ω ===> critical damped response
# vc(t)=(A1​+A2​t)e−αt


# =========================== Source-Free RLC Circuit Response ===============================
# This program handles parallel or series RLC circuit response (user chooses)
# It calculates and prints the total response for over-damped, under-damped, and critically damped cases

import cmath

# ask user whether circuit is series or parallel
circuit_type = input("Enter circuit type (series/parallel): ").strip().lower()

# ask user to enter value of capacitor
C = float(input("Enter value of capacitor (F): "))
# ask user to enter value of inductor
L = float(input("Enter value of inductor (H): "))
# ask user to enter value of resistor
R = float(input("Enter value of resistor (Ω): "))

# initial conditions
V0 = float(input("Enter initial capacitor voltage Vc(0): "))
I0 = float(input("Enter initial current I(0): "))

# ======================== CALCULATIONS ========================
if circuit_type == "parallel":
    alpha = 1 / (2 * R * C)
    omega_not = 1 / cmath.sqrt(L * C)
else:  # series
    alpha = R / (2 * L)
    omega_not = 1 / cmath.sqrt(L * C)

omega_not = omega_not.real

print(f"\nCalculated α = {round(alpha, 4)}")
print(f"Calculated ω₀ = {round(omega_not, 4)}")

# ======================== CASE 1: OVER-DAMPED ========================
if alpha > omega_not:
    print("\n******* Response of your circuit is Over-Damped *******")

    s1 = -alpha + cmath.sqrt(alpha ** 2 - omega_not ** 2)
    s2 = -alpha - cmath.sqrt(alpha ** 2 - omega_not ** 2)

    s1 = round(s1.real, 4)
    s2 = round(s2.real, 4)

    print(f"s1 = {s1}")
    print(f"s2 = {s2}")

    # A1 and A2 from initial conditions
    A1 = ((I0 / C) - (V0 * s2)) / (s1 - s2)
    A2 = V0 - A1

    A1 = round(A1, 4)
    A2 = round(A2, 4)

    print(f"A1 = {A1}")
    print(f"A2 = {A2}")

    print("\nFinal Overdamped Response:")
    print(f"Vc(t) = ({A1})·e^({s1}·t) + ({A2})·e^({s2}·t)")


# ======================== CASE 2: UNDER-DAMPED ========================
elif alpha < omega_not:
    print("\n******* Response of your circuit is Under-Damped *******")

    omega_d = cmath.sqrt(omega_not ** 2 - alpha ** 2).real
    print(f"ωd = {round(omega_d, 4)}")

    # Using initial conditions:
    # vc(0) = A1 = V0
    # derivative: dvc/dt(0) = -αV0 + ωd*A2 = I0/C
    # => A2 = ((I0/C) + αV0) / ωd
    A1 = V0
    A2 = ((I0 / C) + alpha * V0) / omega_d

    A1 = round(A1, 4)
    A2 = round(A2, 4)

    print(f"A1 = {A1}")
    print(f"A2 = {A2}")

    print("\nFinal Underdamped Response:")
    print(f"Vc(t) = e^(-{round(alpha,4)}·t) × ({A1}·cos({round(omega_d,4)}·t) + {A2}·sin({round(omega_d,4)}·t))")


# ======================== CASE 3: CRITICALLY DAMPED ========================
else:
    print("\n******* Response of your circuit is Critically Damped *******")

    s = -alpha
    # vc(0) = A1 = V0
    # derivative: dvc/dt(0) = -αA1 + A2 = I0/C
    A1 = V0
    A2 = (I0 / C) + alpha * V0

    A1 = round(A1, 4)
    A2 = round(A2, 4)

    print(f"A1 = {A1}")
    print(f"A2 = {A2}")

    print("\nFinal Critically Damped Response:")
    print(f"Vc(t) = e^(-{round(alpha,4)}·t) × ({A1} + {A2}·t)")

# ======================== END ========================