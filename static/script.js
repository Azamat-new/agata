var map = L.map('map').setView([42.8746, 74.5850], 13);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
var markers = [];

window.onload = function() { searchSadiki(); };

function searchSadiki() {
    var district = document.getElementById('districtInput').value.trim().toLowerCase();
    var maxPrice = parseInt(document.getElementById('priceInput').value);

    fetch('/api/sadiki')
        .then(function(r) { return r.json(); })
        .then(function(data) {
            markers.forEach(function(m) { map.removeLayer(m); });
            markers = [];
            document.getElementById('sadikiList').innerHTML = '';

            var found = false;

            data.forEach(function(s) {
                if (district && s.address.toLowerCase().indexOf(district) === -1) return;
                if (maxPrice && s.price > maxPrice) return;

                found = true;

                var m = L.marker([s.lat, s.lon]).addTo(map)
                    .bindPopup('<b>' + s.name + '</b><br>' + s.price + ' сом');
                markers.push(m);

                var freeText = (s.free > 0) ? '✅ ' + s.free + ' мест' : '❌ Нет мест';
                var bronBtn = (s.free > 0) ? '<button class="btn" onclick="event.stopPropagation(); openBron(' + s.id + ',\'' + s.name + '\')">📅 Забронировать (1000 сом)</button>' : '';

                var reviewsHtml = '';
                if (s.reviews) {
                    s.reviews.forEach(function(r) {
                        reviewsHtml += '<div style="background:#f0f0f0;padding:5px;border-radius:5px;margin:3px 0;"><b>' + r.name + '</b> ⭐' + r.rating + ': ' + r.text + '</div>';
                    });
                }

                document.getElementById('sadikiList').innerHTML +=
                    '<div class="card" onclick="map.setView([' + s.lat + ',' + s.lon + '], 16)">' +
                    '<img src="' + s.photo + '" style="width:100%;max-height:200px;object-fit:cover;border-radius:10px;margin-bottom:10px;">' +
                    '<h3>' + s.name + ' ⭐' + s.rating + '</h3>' +
                    '<div>📍 ' + s.address + '</div>' +
                    '<div class="price">💰 ' + s.price + ' сом/мес</div>' +
                    '<div>👶 ' + s.age + ' | 📞 ' + s.phone + '</div>' +
                    '<div>' + freeText + '</div>' +
                    '<p><b>Условия:</b><br>' + s.conditions + '</p>' +
                    '<p><b>Отзывы:</b></p>' + reviewsHtml +
                    '<button class="btn btn-blue" onclick="event.stopPropagation(); window.open(\'tel:' + s.phone + '\')">📞 Позвонить</button>' +
                    bronBtn +
                    '</div>';
            });

            if (!found) {
                document.getElementById('sadikiList').innerHTML = '<p style="text-align:center;padding:20px;">Ничего не найдено</p>';
            }

            if (markers.length) {
                map.fitBounds(new L.featureGroup(markers).getBounds().pad(0.1));
            }
        });
}

function resetFilters() {
    document.getElementById('districtInput').value = '';
    document.getElementById('priceInput').value = '';
    searchSadiki();
}

function openBron(id, name) {
    currentBronId = id;
    document.getElementById('bronSadikName').innerText = '🏠 ' + name + ' — бронь 1000 сом';
    document.getElementById('bronModal').style.display = 'flex';
}

function closeBron() {
    document.getElementById('bronModal').style.display = 'none';
}

function submitBron() {
    var name = document.getElementById('bronName').value;
    var phone = document.getElementById('bronPhone').value;
    var child = document.getElementById('bronChild').value;
    if (!name || !phone || !child) { alert('Заполните все поля!'); return; }
    alert('✅ Бронь оформлена!\n\n🏠 ' + document.getElementById('bronSadikName').innerText + '\n👤 ' + name + '\n📞 ' + phone + '\n👶 ' + child + '\n\n💰 1000 сом — оплата в садике');
    document.getElementById('bronName').value = '';
    document.getElementById('bronPhone').value = '';
    document.getElementById('bronChild').value = '';
    closeBron();
}