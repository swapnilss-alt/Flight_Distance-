import math
import folium


cities = {
    "New York": (40.7128, -74.0060),
    "London": (51.5074, -0.1278),
    "Paris": (48.8566, 2.3522),
    "Tokyo": (35.6895, 139.6917), 
    "Delhi": (28.6139, 77.2090),
    "Sydney": (-33.8688, 151.2093),
    "Mumbai": (19.0761, 72.8774),
    "Pune": (18.5196, 73.8553),
    "Kolkata": (22.5726, 88.3639)
}




average_speed_kmh = 900

def haversine(lat1, lon1, lat2, lon2):
    """Calculate great-circle distance between two points on Earth."""
    R = 6371  
    lat1_rad, lat2_rad = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def calculate_flight_time(distance_km, speed_kmh):
    """Calculate flight time in hours and minutes."""
    time_hours = distance_km / speed_kmh
    hours = int(time_hours)
    minutes = int((time_hours - hours) * 60)
    return hours, minutes

def create_map(city1, city2, coord1, coord2):
    """Create a Folium map showing the flight path between two cities."""
    
    mid_lat = (coord1[0] + coord2[0]) / 2
    mid_lon = (coord1[1] + coord2[1]) / 2
    
   
    m = folium.Map(location=[mid_lat, mid_lon], zoom_start=3)
    
    folium.Marker(coord1, tooltip=city1, popup=f"{city1}\n{coord1[0]:.4f}, {coord1[1]:.4f}", icon=folium.Icon(color="blue")).add_to(m)
    folium.Marker(coord2, tooltip=city2, popup=f"{city2}\n{coord2[0]:.4f}, {coord2[1]:.4f}", icon=folium.Icon(color="red")).add_to(m)
    
    
    folium.PolyLine([coord1, coord2], color="green", weight=3, opacity=0.8).add_to(m)
    
    map_file = f"{city1}_to_{city2}_flight_map.html"
    m.save(map_file)
    return map_file

def main():
    print("Available cities:")
    for city in cities:
        print(f"- {city}")
    
    city1 = input("Enter the departure city: ").title()
    city2 = input("Enter the destination city: ").title()
    
    if city1 not in cities or city2 not in cities:
        print("Error: One or both city names are not in the list. Please select from the available cities.")
        return
    
    coord1 = cities[city1]
    coord2 = cities[city2]
    
    distance_km = haversine(coord1[0], coord1[1], coord2[0], coord2[1])
    hours, minutes = calculate_flight_time(distance_km, average_speed_kmh)
    
    print(f"\nFlight Information:")
    print(f"From: {city1} ({coord1[0]:.4f}, {coord1[1]:.4f})")
    print(f"To: {city2} ({coord2[0]:.4f}, {coord2[1]:.4f})")
    print(f"Distance: {distance_km:.2f} km")
    print(f"Estimated flight time: {hours} hours and {minutes} minutes (at {average_speed_kmh} km/h average speed)")
    
    map_file = create_map(city1, city2, coord1, coord2)
    print(f"\nThe flight path map has been saved as '{map_file}'. Open this file in a web browser to view the route.")

if __name__ == "__main__":
    main()
