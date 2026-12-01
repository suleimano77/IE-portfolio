# Line balance: checks every station on a made-up assembly line against
# takt time, finds the bottleneck, and works out how well balanced the line is.

# Cycle time of each station, in minutes per unit (made-up numbers)
STATIONS = {
    "Cutting": 1.2,
    "Drilling": 1.4,
    "Welding": 1.6,
    "Assembly": 1.1,
    "Painting": 1.3,
    "Packing": 0.8,
}


def main():
    takt = get_takt()

    for name, cycle in STATIONS.items():
        print(f"{name:<10} {cycle:.1f} min  {status(cycle, takt)}")

    slowest = bottleneck(STATIONS)
    print(f"\nBottleneck: {slowest} at {STATIONS[slowest]:.1f} min per unit")

    # Balance efficiency: total work / (number of stations x slowest station)
    total = sum(STATIONS.values())
    efficiency = total / (len(STATIONS) * STATIONS[slowest])
    print(f"Line balance efficiency: {efficiency:.0%}")


def get_takt():
    while True:
        try:
            takt = float(input("Takt time (minutes per unit): "))
        except ValueError:
            print("Type a number, like 1.5")
            continue
        if takt > 0:
            return takt
        print("Takt time has to be more than 0")


def status(cycle, takt):
    if cycle > takt:
        return "Bottleneck: can't keep up"
    elif cycle >= 0.9 * takt:
        return "Tight"
    else:
        return "OK"


def bottleneck(stations):
   
    longest = 0
    bottleneck_station = None
    for name, cycle in stations.items():
        if cycle > longest:
            longest = cycle
            bottleneck_station = name
    return bottleneck_station


main()
