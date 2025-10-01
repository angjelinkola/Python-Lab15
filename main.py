from A_faktorial import faktorial
from B_shuma_shifrave import shuma_shifrave
from C_gcd import gcd
from D_reverse import kthim_teksti

# Testime bazë
assert faktorial(0) == 1
assert faktorial(5) == 120
assert faktorial(-3) == -1

assert shuma_shifrave(123) == 6
assert shuma_shifrave(1005) == 6
assert shuma_shifrave(-2) == -1

assert gcd(24, 18) == 6
assert gcd(0, 0) == -1
assert gcd(-5, 15) == -1

assert kthim_teksti("Shqip") == "piqhS"
assert kthim_teksti("") == ""
assert kthim_teksti("ab") == "ba"

print("Testet kaluan me sukses.")
