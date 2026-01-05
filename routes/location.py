from flask import Blueprint, request, jsonify
from models import db, Station
# from utils.distance import haversine_distance # Will implement utils later
import math

location_bp = Blueprint('location', __name__)

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    delta_lat = math.radians(lat2 - lat1)
    delta_lon = math.radians(lon2 - lon1)
    a = (math.sin(delta_lat / 2) ** 2 +
         math.cos(lat1_rad) * math.cos(lat2_rad) *
         math.sin(delta_lon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

CITY_BOUNDARIES = {
    'pune': {'lat_min': 18.45, 'lat_max': 18.65, 'lng_min': 73.75, 'lng_max': 73.95},
    'nagpur': {'lat_min': 21.05, 'lat_max': 21.25, 'lng_min': 79.00, 'lng_max': 79.20},
    'mumbai': {'lat_min': 18.90, 'lat_max': 19.30, 'lng_min': 72.80, 'lng_max': 72.95}
}

@location_bp.route('/detect-city', methods=['POST'])
def detect_city():
    data = request.get_json()
    lat = float(data.get('latitude'))
    lng = float(data.get('longitude'))
    
    detected_city = None
    confidence = 0.0
    
    for city, bounds in CITY_BOUNDARIES.items():
        if (bounds['lat_min'] <= lat <= bounds['lat_max'] and 
            bounds['lng_min'] <= lng <= bounds['lng_max']):
            detected_city = city
            confidence = 0.95
            break
            
    if not detected_city:
        # Fallback to nearest city center
        city_centers = {
            'pune': (18.5204, 73.8567),
            'nagpur': (21.1458, 79.0882),
            'mumbai': (19.0760, 72.8777)
        }
        min_dist = float('inf')
        for city, (clat, clng) in city_centers.items():
            dist = haversine_distance(lat, lng, clat, clng)
            if dist < min_dist:
                min_dist = dist
                detected_city = city
        confidence = 0.60
        
    return jsonify({'city': detected_city, 'confidence': confidence})

@location_bp.route('/nearest-station', methods=['GET'])
def get_nearest_station():
    lat = float(request.args.get('lat'))
    lng = float(request.args.get('lng'))
    city = request.args.get('city', '').lower()
    
    query = Station.query.filter_by(is_operational=True)
    if city:
        query = query.filter_by(city=city)
    stations = query.all()
    
    if not stations:
        return jsonify({'error': 'No stations found'}), 404
        
    station_distances = []
    for s in stations:
        dist = haversine_distance(lat, lng, s.latitude, s.longitude)
        station_distances.append({'station': s.to_dict(), 'distance_km': round(dist, 2)})
        
    station_distances.sort(key=lambda x: x['distance_km'])
    
    return jsonify({
        'nearest': station_distances[0]['station']['name'],
        'distance_km': station_distances[0]['distance_km'],
        'suggestions': [{'name': sd['station']['name'], 'distance_km': sd['distance_km']} for sd in station_distances[:3]]
    })

@location_bp.route('/stations/<city>')
def list_stations(city):
    stations = Station.query.filter_by(city=city).all()
    return jsonify({'stations': [s.to_dict() for s in stations]})
