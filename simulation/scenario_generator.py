SCENARIOS = [
 {"name":"empty_crossing","speed_kmh":45,"distance_m":100,"user_type":"none","occupancy_s":0,"present":False,"communication":True,"radar":True,"crossing_sensor":True},
 {"name":"pedestrian_entering","speed_kmh":55,"distance_m":65,"user_type":"pedestrian","occupancy_s":5,"present":True,"communication":True,"radar":True,"crossing_sensor":True},
 {"name":"pedestrian_occupying","speed_kmh":70,"distance_m":35,"user_type":"pedestrian","occupancy_s":7,"present":True,"communication":True,"radar":True,"crossing_sensor":True},
 {"name":"tractor_side_road","speed_kmh":50,"distance_m":45,"user_type":"tractor","occupancy_s":6,"present":True,"communication":True,"radar":True,"crossing_sensor":True},
 {"name":"fast_approach","speed_kmh":90,"distance_m":55,"user_type":"cyclist","occupancy_s":8,"present":True,"communication":True,"radar":True,"crossing_sensor":True},
 {"name":"communication_loss","speed_kmh":60,"distance_m":70,"user_type":"pedestrian","occupancy_s":6,"present":True,"communication":False,"radar":True,"crossing_sensor":True},
 {"name":"radar_failure","speed_kmh":60,"distance_m":70,"user_type":"pedestrian","occupancy_s":6,"present":True,"communication":True,"radar":False,"crossing_sensor":True},
 {"name":"crossing_sensor_failure","speed_kmh":40,"distance_m":50,"user_type":"unknown","occupancy_s":0,"present":False,"communication":True,"radar":True,"crossing_sensor":False},
]
