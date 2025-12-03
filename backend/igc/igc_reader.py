from datetime import datetime
from .igc_utils import parse_time, distancia_total, tempo_minutos

def _parse_b_line(line):
    try:
        time_str = line[1:7]
        # latitude
        lat_deg = int(line[7:9])
        lat_min = int(line[9:11])
        lat_thousand = int(line[11:14])
        lat_dir = line[14]
        # longitude
        lon_deg = int(line[15:18])
        lon_min = int(line[18:20])
        lon_thousand = int(line[20:23])
        lon_dir = line[23]
        # volume alt: posições 25:30 (pode variar)
        alt = None
        try:
            alt = int(line[25:30])
        except:
            alt = None

        lat = lat_deg + (lat_min + lat_thousand/1000.0)/60.0
        if lat_dir == 'S':
            lat = -lat
        lon = lon_deg + (lon_min + lon_thousand/1000.0)/60.0
        if lon_dir == 'W':
            lon = -lon

        return time_str, lat, lon, alt
    except Exception:
        return None, None, None, None

def analisar_igc(path):
    coords = []  # lista de (datetime, lat, lon)
    date_obj = None
    first_time = None
    last_time = None

    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # tenta encontrar data em header H (H...DTE...)
            if line.startswith('H') and 'DTE' in line:
                import re
                m = re.search(r'(\d{6})', line)
                if m:
                    datestr = m.group(1)
                    day = int(datestr[0:2])
                    month = int(datestr[2:4])
                    year = int(datestr[4:6]) + 2000
                    date_obj = datetime(year, month, day).date()

            if line.startswith('B'):
                time_str, lat, lon, alt = _parse_b_line(line)
                if time_str is None:
                    continue
                if date_obj is None:
                    date_obj = datetime.utcnow().date()
                dt = parse_time(date_obj, time_str)
                if first_time is None:
                    first_time = dt
                last_time = dt
                coords.append((dt, lat, lon))

    coord_pairs = [(c[1], c[2]) for c in coords if c[1] is not None and c[2] is not None]
    total_km = distancia_total(coord_pairs)
    total_min = tempo_minutos(first_time, last_time) if first_time and last_time else None

    return {
        "points_count": len(coord_pairs),
        "distance_km": round(total_km, 3),
        "time_min": round(total_min, 2) if total_min is not None else None,
        "start_time": first_time.isoformat() if first_time else None,
        "end_time": last_time.isoformat() if last_time else None
    }
