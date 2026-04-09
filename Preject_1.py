# Project 1: Pencari 3 Lokasi terdekat
# Untuk portofolio GIS Developer

import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
import math

# Use Data Sample
data_tempat = {
    'nama' : [
        'Pasar Junti', 'Alfamart', 'Borma', 'Superindo', 'SPBU Al Masoem', 'Apotek Almasoem', 'Puskesmas Katapang', 'indomaret', 'SPX Express Soreang 3 Hub', 'SMPN 1 KAtapang'
    ],
    'latitude' : [
        -7.000218637895901, -6.999811428483935, -6.996824458596178, -6.996507017703872, -7.0099132592803635, -7.010143554948051, -7.010369698189721, -7.0090269799031715, -7.007159387777959, -7.006911374127965
    ],
    'longitude' : [
        107.56089555943747, 107.55795999645719, 107.55455731418259, 107.55460985058485, 107.55073195064091, 107.551025875591, 107.55079377701487, 107.55096712776883, 107.5508515032289, 107.55170924819728
    ]
}

# use to GeoDataFrame
df = pd.DataFrame(data_tempat)
geometry = [Point(xy) for xy in zip(df.longitude, df.latitude)]
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

#use home coordinate
print("=" * 50)
print("Pencari 3 Lokasi Terdekat")
print("=" * 50)
print()

# search Home Coordinate
print("Cara Mendapatkan Koordinat Rumahmu:")
print("1. Buka Google Maps")
print("2. klik kanan di lokasi rumahmu")
print("3. klik 'what's here?'")
print("4. Lihat angka yang muncul")
print()

rumah_lat = float(input("Masukan Latitude rumah mu: "))
rumah_long = float(input("Masukan Longitude rumah mu: "))

rumah_point = Point(rumah_long, rumah_lat)

# Hitung jarak
def hitung_jarak(lat1, Long1, lat2, long2):
    R = 6371 # Radius bumi dalam km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(long2 - Long1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

# Hitung jarak ke semua tempat
gdf['jarak_km'] = gdf.apply(
    lambda row: hitung_jarak(rumah_lat, rumah_long, row.latitude, row.longitude), axis=1
)

#urutan dan mengambil 3 sampel terdekat
terdekat = gdf.sort_values('jarak_km').head(3)

#Tampilkan hasil
print("/n" + "=" * 50)
print("✅ 3 Tempat terdekat dari Rumahmu: ")
print("=" * 50)
print()

for i, row in terdekat.iterrows():
    print(f"{i+1}. {row['nama']}")
    print(f"📍 Jarak: {row['jarak_km']:.2f} km")
    print(f" 🗺️ Koordinat: ({row['latitude']}, {row['longitude']})")
    print()

#simpan hasil ke file
terdekat.to_file("hasil_terdekat.geojson", driver="GeoJSON")
print("📁 Hasil juga di simpan ke file 'hasil_terdekar.geojson'")
print("\n✨ Proyek selesai✨")