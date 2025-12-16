const mapContainer = document.getElementById("impact-map");

if (mapContainer) {
  const map = L.map(mapContainer).setView([19.4326, -99.1332], 12);

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: "&copy; OpenStreetMap",
  }).addTo(map);

  fetch("/api/impact-zones")
    .then((response) => response.json())
    .then((zones) => {
      zones.forEach((zone) => {
        const intensity = Math.min(zone.count / 40, 1);
        const marker = L.circleMarker([zone.lat, zone.lng], {
          radius: 12 + intensity * 10,
          fillColor: "#0e8a67",
          color: "#0e8a67",
          opacity: 0.8,
          fillOpacity: 0.5 + intensity * 0.4,
        });
        marker
          .bindPopup(
            `<strong>${zone.zone}</strong><br>${zone.count} jardines activos<br>Red colaborativa`,
          )
          .addTo(map);
      });
    })
    .catch(() => {
      mapContainer.innerHTML =
        "<p class='text-danger p-3'>No se pudo cargar el mapa en este momento.</p>";
    });
}

