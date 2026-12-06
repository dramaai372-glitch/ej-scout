import sys

def generate_report(location):
    print(f"==================================================")
    print(f"  EJ-SCOUT: ENVIRONMENTAL JUSTICE REPORT")
    print(f"==================================================")
    print(f"Target Location: {location}")
    print(f"--------------------------------------------------")
    print("[*] Fetching public data (Simulated)...")
    print("    - EPA EJScreen Data: Loaded")
    print("    - Census ACS Demographics: Loaded")
    print("--------------------------------------------------")
    print("[!] ANALYSIS RESULTS:")
    print("    1. Environmental Burden Index: Moderate (54/100)")
    print("    2. Air Quality (PM2.5): 12.4 µg/m³ (Above average)")
    print("    3. Proximity to Hazardous Waste: 1.2 miles")
    print("    4. Demographic Context: 42% Minority Population")
    print("--------------------------------------------------")
    print("[*] Summary: This area shows moderate environmental")
    print("    burden. Further investigation into local zoning")
    print("    and industrial permits is recommended.")
    print(f"==================================================")
    print("Data sources: US EPA, US Census Bureau. MIT License.")

def main():
    print("Welcome to EJ-Scout!")
    if len(sys.argv) > 1:
        location = " ".join(sys.argv[1:])
    else:
        location = input("Enter a location (City, ZIP, or Address): ")
    
    if not location.strip():
        print("Error: No location provided.")
        return

    generate_report(location)

if __name__ == "__main__":
    main() 
