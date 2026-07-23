import math


# ============================================
#        ORBITAL MECHANICS SIMULATOR
# ============================================

print("============================================")
print("        Orbital Mechanics Simulator 🌍")
print("============================================")


# ============================================
#              EARTH DATA
# ============================================

# Universal Gravitational Constant
universal_gravitational_constant = 6.67430e-11

# Earth's mass
earth_mass = 5.972e24

# Earth's radius in meters
earth_radius = 6.371e6


# ============================================
#              USER INPUT
# ============================================

# Altitude input
altitude = float(
    input("\nEnter altitude above Earth's surface (m): ")
)

# Velocity input
velocity = float(
    input("Enter velocity (m/s): ")
)


# ============================================
#          ORBITAL CALCULATIONS
# ============================================

# Distance from the center of Earth
distance_from_center = altitude + earth_radius

# Required velocity for a circular orbit
orbital_velocity = math.sqrt(
    (universal_gravitational_constant * earth_mass)
    / distance_from_center
)

# Calculate gravitational acceleration
gravity = (
    universal_gravitational_constant * earth_mass
) / distance_from_center ** 2


# ============================================
#              SIMULATION RESULTS
# ============================================

print("\n============================================")
print("              SIMULATION RESULTS")
print("============================================")

print(f"Altitude: {altitude:,.0f} m")

print(
    f"Distance from Earth's center: "
    f"{distance_from_center:,.0f} m"
)

print(
    f"Gravitational acceleration: "
    f"{gravity:.2f} m/s²"
)

print(
    f"Circular orbital velocity: "
    f"{orbital_velocity:,.0f} m/s"
)


# ============================================
#           ORBITAL VELOCITY CHECK
# ============================================

if velocity < orbital_velocity:

    print(
        "\nThe object is moving too slowly "
        "for a circular orbit."
    )

elif velocity == orbital_velocity:

    print(
        "\nThe object is at circular "
        "orbital velocity."
    )

else:

    print(
        "\nThe object is moving faster than "
        "circular orbital velocity."
    )