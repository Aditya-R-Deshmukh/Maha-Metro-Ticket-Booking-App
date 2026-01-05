from app import create_app
from extensions import db
from models import Station

app = create_app()

# Data as of Early 2026 (Projected) - Strictly Operational Lines
STATIONS_DATA = {
    'pune': [
        # Purple Line (PCMC to Swargate) - FULLY OPERATIONAL
        {'name': 'PCMC Bhavan', 'lat': 18.6277, 'lng': 73.7975},
        {'name': 'Sant Tukaram Nagar', 'lat': 18.6041, 'lng': 73.8166},
        {'name': 'Bhosari (Nashik Phata)', 'lat': 18.5997, 'lng': 73.8211},
        {'name': 'Kasarwadi', 'lat': 18.5886, 'lng': 73.8258},
        {'name': 'Phugewadi', 'lat': 18.5756, 'lng': 73.8341},
        {'name': 'Dapodi', 'lat': 18.5714, 'lng': 73.8361},
        {'name': 'Bopodi', 'lat': 18.5606, 'lng': 73.8378},
        {'name': 'Khadki', 'lat': 18.5528, 'lng': 73.8407},
        {'name': 'Range Hills', 'lat': 18.5398, 'lng': 73.8454},
        {'name': 'Shivajinagar', 'lat': 18.5308, 'lng': 73.8475},
        {'name': 'Civil Court', 'lat': 18.5283, 'lng': 73.8546, 'interchange': True},
        {'name': 'Budhwar Peth', 'lat': 18.5186, 'lng': 73.8572},
        {'name': 'Mandai', 'lat': 18.5135, 'lng': 73.8558},
        {'name': 'Swargate', 'lat': 18.5020, 'lng': 73.8584},
        
        # Aqua Line (Vanaz to Ramwadi) - FULLY OPERATIONAL
        {'name': 'Vanaz', 'lat': 18.5078, 'lng': 73.8018},
        {'name': 'Anand Nagar', 'lat': 18.5085, 'lng': 73.8115},
        {'name': 'Ideal Colony', 'lat': 18.5098, 'lng': 73.8180},
        {'name': 'Nal Stop', 'lat': 18.5109, 'lng': 73.8272},
        {'name': 'Garware College', 'lat': 18.5126, 'lng': 73.8358},
        {'name': 'Deccan Gymkhana', 'lat': 18.5158, 'lng': 73.8422},
        {'name': 'Sambhaji Park', 'lat': 18.5180, 'lng': 73.8470},
        {'name': 'PMC', 'lat': 18.5204, 'lng': 73.8522},
        {'name': 'Civil Court', 'lat': 18.5283, 'lng': 73.8546, 'interchange': True}, # Duplicate entry for line logic if needed, but DB enforcement prevents. IDK if backend handles lines separately yet. Assuming simplified station list.
        {'name': 'Mangalwar Peth', 'lat': 18.5252, 'lng': 73.8601},
        {'name': 'Ruby Hall Clinic', 'lat': 18.5298, 'lng': 73.8700},
        {'name': 'Bund Garden', 'lat': 18.5323, 'lng': 73.8785},
        {'name': 'Yerawada', 'lat': 18.5365, 'lng': 73.8860},
        {'name': 'Kalyani Nagar', 'lat': 18.5412, 'lng': 73.8990},
        {'name': 'Ramwadi', 'lat': 18.5458, 'lng': 73.9100}
    ],
    'nagpur': [
        # Orange Line (Khapri to Automotive Square)
        {'name': 'Khapri', 'lat': 21.0531, 'lng': 79.0558},
        {'name': 'New Airport', 'lat': 21.0600, 'lng': 79.0570},
        {'name': 'Airport', 'lat': 21.0667, 'lng': 79.0583},
        {'name': 'Ujwal Nagar', 'lat': 21.0750, 'lng': 79.0600},
        {'name': 'Jaiprakash Nagar', 'lat': 21.0850, 'lng': 79.0630},
        {'name': 'Chhatrapati Square', 'lat': 21.1000, 'lng': 79.0700},
        {'name': 'Ajni Square', 'lat': 21.1150, 'lng': 79.0750},
        {'name': 'Rahate Colony', 'lat': 21.1250, 'lng': 79.0800},
        {'name': 'Congress Nagar', 'lat': 21.1350, 'lng': 79.0850},
        {'name': 'Sitabuldi', 'lat': 21.1458, 'lng': 79.0882, 'interchange': True}, # Interchange
        {'name': 'Zero Mile', 'lat': 21.1500, 'lng': 79.0900},
        {'name': 'Kasturchand Park', 'lat': 21.1550, 'lng': 79.0920},
        {'name': 'Gaddigodam Square', 'lat': 21.1650, 'lng': 79.0950},
        {'name': 'Kadvi Chowk', 'lat': 21.1750, 'lng': 79.1000},
        {'name': 'Indora Square', 'lat': 21.1850, 'lng': 79.1050},
        {'name': 'Nari Road', 'lat': 21.1900, 'lng': 79.1100},
        {'name': 'Automotive Square', 'lat': 21.1965, 'lng': 79.1174},
        
        # Aqua Line (Lokmanya Nagar to Prajapati Nagar)
        {'name': 'Lokmanya Nagar', 'lat': 21.1278, 'lng': 78.9858},
        {'name': 'Bansi Nagar', 'lat': 21.1300, 'lng': 78.9950},
        {'name': 'Vasudev Nagar', 'lat': 21.1320, 'lng': 79.0050},
        {'name': 'Rachana Ring Road', 'lat': 21.1340, 'lng': 79.0150},
        {'name': 'Subhash Nagar', 'lat': 21.1360, 'lng': 79.0250},
        {'name': 'Dharampeth College', 'lat': 21.1380, 'lng': 79.0350},
        {'name': 'LAD College', 'lat': 21.1400, 'lng': 79.0450},
        {'name': 'Shankar Nagar', 'lat': 21.1420, 'lng': 79.0550},
        {'name': 'Institute of Engineers', 'lat': 21.1440, 'lng': 79.0650},
        {'name': 'Jhansi Rani Square', 'lat': 21.1450, 'lng': 79.0750},
        # Sitabuldi (Already added)
        {'name': 'Cotton Market', 'lat': 21.1470, 'lng': 79.0950},
        {'name': 'Nagpur Railway Station', 'lat': 21.1480, 'lng': 79.1050},
        {'name': 'Dosar Vaisya Square', 'lat': 21.1500, 'lng': 79.1150},
        {'name': 'Agrasen Square', 'lat': 21.1520, 'lng': 79.1250},
        {'name': 'Chitar Oli Square', 'lat': 21.1540, 'lng': 79.1350},
        {'name': 'Telephone Exchange', 'lat': 21.1560, 'lng': 79.1450},
        {'name': 'Ambedkar Square', 'lat': 21.1570, 'lng': 79.1500},
        {'name': 'Vaishnodevi Square', 'lat': 21.1575, 'lng': 79.1525},
        {'name': 'Prajapati Nagar', 'lat': 21.1578, 'lng': 79.1558}
    ],
    'mumbai': [
        # Line 1 (Versova-Andheri-Ghatkopar)
        {'name': 'Versova', 'lat': 19.1302, 'lng': 72.8157},
        {'name': 'D N Nagar', 'lat': 19.1250, 'lng': 72.8250}, # Interchange w Line 2A
        {'name': 'Azad Nagar', 'lat': 19.1220, 'lng': 72.8350},
        {'name': 'Andheri', 'lat': 19.1197, 'lng': 72.8465, 'interchange': True}, # Interchange w Line 7 & Suburban
        {'name': 'Western Express Highway', 'lat': 19.1150, 'lng': 72.8550},
        {'name': 'Chakala (JB Nagar)', 'lat': 19.1100, 'lng': 72.8650},
        {'name': 'Airport Road', 'lat': 19.1050, 'lng': 72.8750},
        {'name': 'Marol Naka', 'lat': 19.1030, 'lng': 72.8850},
        {'name': 'Saki Naka', 'lat': 19.1000, 'lng': 72.8950},
        {'name': 'Asalpha', 'lat': 19.0950, 'lng': 72.9000},
        {'name': 'Ghatkopar', 'lat': 19.0860, 'lng': 72.9080},
        
        # Line 2A (Dahisar E to D N Nagar) - Yellow Line
        {'name': 'Dahisar East', 'lat': 19.2500, 'lng': 72.8590},
        {'name': 'Anand Nagar', 'lat': 19.2400, 'lng': 72.8580},
        {'name': 'Kandarpada', 'lat': 19.2300, 'lng': 72.8550},
        {'name': 'Mandapeshwar', 'lat': 19.2200, 'lng': 72.8500},
        {'name': 'Eksar', 'lat': 19.2100, 'lng': 72.8450},
        {'name': 'Borivali West', 'lat': 19.2000, 'lng': 72.8400},
        {'name': 'Pahadi Eksar', 'lat': 19.1900, 'lng': 72.8350},
        {'name': 'Kandivali West', 'lat': 19.1800, 'lng': 72.8300},
        {'name': 'Dahanukarwadi', 'lat': 19.1700, 'lng': 72.8250},
        {'name': 'Valnai', 'lat': 19.1600, 'lng': 72.8250},
        {'name': 'Malad West', 'lat': 19.1500, 'lng': 72.8250},
        {'name': 'Lower Malad', 'lat': 19.1400, 'lng': 72.8250},
        {'name': 'Bangur Nagar', 'lat': 19.1350, 'lng': 72.8250},
        {'name': 'Goregaon West', 'lat': 19.1300, 'lng': 72.8250},
        {'name': 'Oshiwara', 'lat': 19.1280, 'lng': 72.8250},
        {'name': 'Lower Oshiwara', 'lat': 19.1260, 'lng': 72.8250},
        # DN Nagar (Already added above)
        
        # Line 7 (Dahisar E to Gundavali) - Red Line
        {'name': 'Ovaripada', 'lat': 19.2450, 'lng': 72.8650},
        {'name': 'National Park', 'lat': 19.2350, 'lng': 72.8650},
        {'name': 'Devipada', 'lat': 19.2250, 'lng': 72.8650},
        {'name': 'Magathane', 'lat': 19.2150, 'lng': 72.8650},
        {'name': 'Poisar', 'lat': 19.2050, 'lng': 72.8650},
        {'name': 'Akurli', 'lat': 19.1950, 'lng': 72.8650},
        {'name': 'Kurar', 'lat': 19.1850, 'lng': 72.8650},
        {'name': 'Dindoshi', 'lat': 19.1750, 'lng': 72.8650},
        {'name': 'Aarey', 'lat': 19.1650, 'lng': 72.8650},
        {'name': 'Goregaon East', 'lat': 19.1550, 'lng': 72.8650},
        {'name': 'Jogeshwari East', 'lat': 19.1450, 'lng': 72.8650},
        {'name': 'Mogra', 'lat': 19.1350, 'lng': 72.8650},
        {'name': 'Gundavali', 'lat': 19.1250, 'lng': 72.8550}, # Interchange w AEWEH
        
        # Line 3 (Aqua) - Phase 1 (Aarey to BKC) - RECENTLY OPENED (Oct 2024 / approximated for 2026 context)
        {'name': 'SEEPZ', 'lat': 19.1170, 'lng': 72.8800},
        {'name': 'MIDC', 'lat': 19.1100, 'lng': 72.8700},
        {'name': 'Marol Naka', 'lat': 19.1030, 'lng': 72.8850}, # Interchange
        {'name': 'CSIA T2', 'lat': 19.0980, 'lng': 72.8750},
        {'name': 'Sahar Road', 'lat': 19.0950, 'lng': 72.8700},
        {'name': 'CSIA T1', 'lat': 19.0900, 'lng': 72.8600},
        {'name': 'Santacruz', 'lat': 19.0800, 'lng': 72.8500},
        {'name': 'Vidyanagari', 'lat': 19.0750, 'lng': 72.8600},
        {'name': 'BKC', 'lat': 19.0700, 'lng': 72.8700},
    ]
}

def force_seed():
    with app.app_context():
        try:
            # Delete all first to avoid conflicts if partial
            Station.query.delete()
            db.session.commit()
            print("Cleared existing stations.")
        except:
            pass
            
        print("Seeding...")
        count = 0
        s_tracker = set()
        
        city_prefixes = {'pune': 'PN', 'nagpur': 'NG', 'mumbai': 'MM'}
        
        for city, stations in STATIONS_DATA.items():
            for s_data in stations:
                try:
                    # Create unique key (city, name)
                    key = (city, s_data['name'])
                    if key in s_tracker:
                        continue
                    
                    # Check DB too in case delete failed
                    if Station.query.filter_by(station_name=s_data['name'], city=city).first():
                        s_tracker.add(key)
                        continue

                    prefix = city_prefixes.get(city, 'XX')
                    raw_code = s_data['name'][:3].upper() + (s_data['name'][-1].upper() if len(s_data['name']) > 0 else 'X')
                    # Ensure code is unique by appending counter
                    final_code = f"{prefix}-{raw_code}-{count}"

                    s = Station(
                        station_name=s_data['name'],
                        station_code=final_code,
                        city=city,
                        line_name='Metro Line', # simplified
                        latitude=s_data['lat'],
                        longitude=s_data['lng'],
                        is_interchange=s_data.get('interchange', False)
                    )
                    db.session.add(s)
                    s_tracker.add(key)
                    count += 1
                except Exception as e:
                    print(f"Prop skip {s_data['name']}: {e}")
        
        try:
            db.session.commit()
            print(f"Successfully seeded {count} stations!")
        except Exception as e:
            print(f"Commit failed: {e}")
            db.session.rollback()

if __name__ == "__main__":
    force_seed()
