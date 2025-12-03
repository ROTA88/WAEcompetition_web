import os
from backend.igc.igc_reader import analisar_igc

POINTS_PER_KM = 5
WAYPOINT_DECOLAGEM_POINTS = 20
WAYPOINT_OTHER_POINTS = 50
GOAL_BONUS = 500
SHORTEST_TIME_BONUS = 15
MAX_WAYPOINTS = 6

def gerar_ranking_from_folder(folder_path):
    results = []
    if not os.path.exists(folder_path):
        return results
    for fname in os.listdir(folder_path):
        if not fname.lower().endswith('.igc'):
            continue
        full = os.path.join(folder_path, fname)
        try:
            info = analisar_igc(full)
        except Exception:
            continue
        distancia = info.get('distance_km', 0)
        time_min = info.get('time_min')
        completou = info.get('points_count', 0) >= MAX_WAYPOINTS

        base = WAYPOINT_DECOLAGEM_POINTS + (MAX_WAYPOINTS-1) * WAYPOINT_OTHER_POINTS + distancia * POINTS_PER_KM
        results.append({
            'file': fname,
            'distance_km': distancia,
            'time_min': time_min,
            'completou': completou,
            'base': round(base,2),
            'final': round(base,2)
        })

    completaram = [r for r in results if r['completou'] and r['time_min'] is not None]
    if completaram:
        menor = min(completaram, key=lambda x: x['time_min'])['time_min']
        for r in results:
            if r['completou'] and r['time_min'] == menor:
                r['final'] = round(r['final'] + SHORTEST_TIME_BONUS, 2)
                r['bonus'] = f"+{SHORTEST_TIME_BONUS} menor tempo"
            else:
                r['bonus'] = ''

    results.sort(key=lambda x: x['final'], reverse=True)
    return results
