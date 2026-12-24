# Kepler's third law: period_years^2 = semi_major_axis_AU^3 (around the Sun).
import math
PLANETS={"Mercury":0.387,"Venus":0.723,"Earth":1.0,"Mars":1.524,"Jupiter":5.203,"Saturn":9.537,"Uranus":19.19,"Neptune":30.07}
def period_years(a):
    if a<=0: raise ValueError("semi-major axis must be positive")
    return a**1.5
def period_days(a): return period_years(a)*365.25
def orbital_speed_km_s(a): return 29.78/math.sqrt(a)  # Earth = 29.78 km/s at 1 AU
def in_habitable_zone(a): return 0.95<=a<=1.37
def main():
    print(f"{'Planet':<10}{'AU':>8}{'Period yr':>11}{'Period days':>13}{'Speed km/s':>12}  Habitable?")
    for name,a in PLANETS.items():
        print(f"{name:<10}{a:>8.3f}{period_years(a):>11.3f}{period_days(a):>13.1f}{orbital_speed_km_s(a):>12.2f}  {in_habitable_zone(a)}")
    print("Custom orbit at 2.5 AU:",round(period_years(2.5),3),"years")
    assert abs(period_years(1.0)-1.0)<1e-9 and 1.87<period_years(1.524)<1.89
    assert orbital_speed_km_s(0.387)>orbital_speed_km_s(30.07)
    print("Self-check passed.")
if __name__=="__main__": main()
