# Name: Thaylianiz Garcia
# Assignment: Planetary Weights
#
# Reflections:
# What I liked: i liked that it involved planets and the instructions were easy to understand
# What I struggled with: I struggled with formatting the output.
# How I aligned the output: I used :22 to pad each label to 22 characters.
# I used :10.2f to right-align each weight in a field of 10 characters
# with two digits after the decimal point. Both widths include spaces.
# Exactly three things I learned:
# 1. I learned how to format the output so the numbers line up.
# 2. I learned how to use f-strings to include values in the output.
# 3. I learned how to convert input from a string to a float.

# Fixed gravity factors relative to Earth.
MERCURY = 0.38
VENUS = 0.91
MOON = 0.165
MARS = 0.38
JUPITER = 2.34
SATURN = 0.93
URANUS = 0.92
NEPTUNE = 1.12
PLUTO = 0.066

# Read the name as a string and convert the weight to a float.
sNameTG = input("What is your name: ")
fEarthWeightTG = float(input("What is your weight: "))

# Calculate each weight separately by multiplication.
fMercuryWeightTG = fEarthWeightTG * MERCURY
fVenusWeightTG = fEarthWeightTG * VENUS
fMoonWeightTG = fEarthWeightTG * MOON
fMarsWeightTG = fEarthWeightTG * MARS
fJupiterWeightTG = fEarthWeightTG * JUPITER
fSaturnWeightTG = fEarthWeightTG * SATURN
fUranusWeightTG = fEarthWeightTG * URANUS
fNeptuneWeightTG = fEarthWeightTG * NEPTUNE
fPlutoWeightTG = fEarthWeightTG * PLUTO

# Match the sample wording and align the numeric fields.
print(f"{sNameTG} here are your weights on our Solar System's planets:")
print(f"{'Weight on Mercury:':22}{fMercuryWeightTG:10.2f}")
print(f"{'Weight on Venus:':22}{fVenusWeightTG:10.2f}")
print(f"{'Weight on our Moon:':22}{fMoonWeightTG:10.2f}")
print(f"{'Weight on Mars:':22}{fMarsWeightTG:10.2f}")
print(f"{'Weight on Jupiter:':22}{fJupiterWeightTG:10.2f}")
print(f"{'Weight on Saturn:':22}{fSaturnWeightTG:10.2f}")
print(f"{'Weight on Uranus:':22}{fUranusWeightTG:10.2f}")
print(f"{'Weight on Neptune:':22}{fNeptuneWeightTG:10.2f}")
print(f"{'Weight on Pluto:':22}{fPlutoWeightTG:10.2f}")
