import math
from datetime import datetime, timedelta

def haversine_distance(lat1, lon1, lat2, lon2):
    # retorna distância em quilômetros
    R = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    c = 2*math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def distancia_total(coords):
    # coords: lista de (lat, lon)
    if not coords or len(coords) < 2:
        return 0.0
    dist = 0.0
    for i in range(1, len(coords)):
        lat1, lon1 = coords[i-1]
        lat2, lon2 = coords[i]
        dist += haversine_distance(lat1, lon1, lat2, lon2)
    return dist

def tempo_minutos(dt_inicio, dt_fim):
    if not dt_inicio or not dt_fim:
        return None
    delta = dt_fim - dt_inicio
    return delta.total_seconds() / 60.0

def parse_time(date_obj, timestr):
    # timestr: HHMMSS ou HHMM
    if not timestr:
        return None
    try:
        h = int(timestr[0:2])
        m = int(timestr[2:4])
        s = int(timestr[4:6]) if len(timestr) >= 6 else 0
        return datetime.combine(date_obj, datetime.min.time()) + timedelta(hours=h, minutes=m, seconds=s)
    except Exception:
        return None
