document.addEventListener('DOMContentLoaded', () => {
    detectUserLocation();
});

let userLocation = null;

async function detectUserLocation() {
    const cityDisplay = document.getElementById('detected-city');
    const loading = document.getElementById('loc-loading');

    if (!navigator.geolocation) {
        console.error("Geolocation not supported");
        loading.textContent = "GPS not supported";
        return;
    }

    navigator.geolocation.getCurrentPosition(async (position) => {
        userLocation = {
            latitude: position.coords.latitude,
            longitude: position.coords.longitude
        };

        try {
            const res = await fetch('/location/detect-city', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(userLocation)
            });
            const data = await res.json();

            if (data.city) {
                if (cityDisplay) cityDisplay.textContent = data.city.toUpperCase();
                // Store in hidden field if exists
                const cityInput = document.getElementById('city-input');
                if (cityInput) cityInput.value = data.city;

                // Load stations for this city
                loadStations(data.city);

                // Find nearest
                findNearest(userLocation, data.city);
            }
        } catch (e) {
            console.error("City detection failed", e);
            loading.textContent = "Detection failed";
        }
    }, (err) => {
        console.error("GPS Error", err);
        loading.textContent = "GPS Denied";
    });
}

async function findNearest(loc, city) {
    try {
        const res = await fetch(`/location/nearest-station?lat=${loc.latitude}&lng=${loc.longitude}&city=${city}`);
        const data = await res.json();

        if (data.nearest) {
            const nearestEl = document.getElementById('nearest-station');
            if (nearestEl) nearestEl.textContent = `${data.nearest} (${data.distance_km} km)`;

            // Auto select
            const fromSelect = document.getElementById('from-station');
            if (fromSelect) {
                for (let opt of fromSelect.options) {
                    if (opt.text.includes(data.nearest)) {
                        opt.selected = true;
                        break;
                    }
                }
            }
        }
    } catch (e) { console.error(e); }
}

// Helper to fill dropdowns (if API endpoint existed, but we might jinja render it mostly)
// We will augment this to fetch stations list if needed, but standard practice is passing to template.
// However, since city changes dynamically, we need an endpoint to get stations list.
// I'll leave loadStations empty for now unless I implement that endpoint.
async function loadStations(city) {
    try {
        const res = await fetch(`/location/stations/${city}`);
        const data = await res.json();

        const selects = ['from-station', 'to-station'];

        if (data.stations && data.stations.length > 0) {
            selects.forEach(id => {
                const el = document.getElementById(id);
                if (el) {
                    el.innerHTML = '<option value="">Select Station</option>';
                    data.stations.forEach(s => {
                        const opt = document.createElement('option');
                        opt.value = s.id;
                        opt.textContent = `${s.name} (${s.line})`;
                        el.appendChild(opt);
                    });
                }
            });
        } else {
            // Handle empty list
            selects.forEach(id => {
                const el = document.getElementById(id);
                if (el) el.innerHTML = '<option value="">No stations found</option>';
            });
        }
    } catch (e) {
        console.error("Station load failed", e);
        // Fallback for error
        const selects = ['from-station', 'to-station'];
        selects.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.innerHTML = '<option value="">Error loading stations</option>';
        });
    }
}
