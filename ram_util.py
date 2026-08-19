# Funktion zur Auswertung der Daten
# => Ihre Aufgabe!
def make_auswertung(daily_data):
    
    # daily_data ist eine Liste von Dictionarys
    # die einzelnen Dictionarys enthalten:
    #   - 'timestamp'
    #   - 'total_ram', angegeben in Byte
    #   - 'used_ram', angegeben in Byte
    #   - 'available_ram', angegeben in Byte 

    # Hier kommt die Auswertungslogik hin
    print("Tagesauswertung gestartet.")


# Testfunktion mit Testdaten
# wird momentan benutzt, um die Auswertung zu testen
def monitor_system_test():
     
	test_data = [
	 {'timestamp': '2026-11-26 00:45:00', 'total_ram': 68719476736, 'used_ram': 15569256448, 'available_ram': 53150220288}, 
     {'timestamp': '2026-11-26 01:45:00', 'total_ram': 68719476736, 'used_ram': 13529146982, 'available_ram': 55190329754}, 
     {'timestamp': '2026-11-26 02:45:00', 'total_ram': 68719476736, 'used_ram': 26091926323, 'available_ram': 42627550413}, 
     {'timestamp': '2026-11-26 03:45:00', 'total_ram': 68719476736, 'used_ram': 29420525978, 'available_ram': 39298950758}, 
     {'timestamp': '2026-11-26 04:45:00', 'total_ram': 68719476736, 'used_ram': 38547331482, 'available_ram': 30172145254}, 
     {'timestamp': '2026-11-26 05:45:00', 'total_ram': 68719476736, 'used_ram': 55512452301, 'available_ram': 13207024435}, 
     {'timestamp': '2026-11-26 06:45:00', 'total_ram': 68719476736, 'used_ram': 58841051955, 'available_ram': 9878424781}, 
     {'timestamp': '2026-11-26 07:45:00', 'total_ram': 68719476736, 'used_ram': 63995012710, 'available_ram': 4724464026}, 
     {'timestamp': '2026-11-26 08:45:00', 'total_ram': 68719476736, 'used_ram': 56156697395, 'available_ram': 12562779341}, 
     {'timestamp': '2026-11-26 09:45:00', 'total_ram': 68719476736, 'used_ram': 35755602739, 'available_ram': 32963873997}, 
     {'timestamp': '2026-11-26 10:45:00', 'total_ram': 68719476736, 'used_ram': 27702539059, 'available_ram': 41016937677}, 
     {'timestamp': '2026-11-26 11:45:00', 'total_ram': 68719476736, 'used_ram': 26736171418, 'available_ram': 41983305318},
     {'timestamp': '2026-11-26 12:45:00', 'total_ram': 68719476736, 'used_ram': 13636521165, 'available_ram': 55082955571},
     {'timestamp': '2026-11-26 13:45:00', 'total_ram': 68719476736, 'used_ram': 60451664691, 'available_ram': 8267812045},
     {'timestamp': '2026-11-26 14:45:00', 'total_ram': 68719476736, 'used_ram': 43057047142, 'available_ram': 25662429594},
     {'timestamp': '2026-11-26 15:45:00', 'total_ram': 68719476736, 'used_ram': 30386893619, 'available_ram': 38332583117},
     {'timestamp': '2026-11-26 16:45:00', 'total_ram': 68719476736, 'used_ram': 35540854374, 'available_ram': 33178622362},
     {'timestamp': '2026-11-26 17:45:00', 'total_ram': 68719476736, 'used_ram': 25898652795, 'available_ram': 42820823941},
     {'timestamp': '2026-11-26 18:45:00', 'total_ram': 68719476736, 'used_ram': 22655952486, 'available_ram': 46063524250},
     {'timestamp': '2026-11-26 19:45:00', 'total_ram': 68719476736, 'used_ram': 17609365914, 'available_ram': 51110110822},
     {'timestamp': '2026-11-26 20:45:00', 'total_ram': 68719476736, 'used_ram': 15547781612, 'available_ram': 53171695124},
     {'timestamp': '2026-11-26 21:45:00', 'total_ram': 68719476736, 'used_ram': 11130407748, 'available_ram': 57589068988},
     {'timestamp': '2026-11-26 22:45:00', 'total_ram': 68719476736, 'used_ram': 9781788017,  'available_ram': 58937688719},
     {'timestamp': '2026-11-26 23:45:00', 'total_ram': 68719476736, 'used_ram': 12659416105, 'available_ram': 56060060631}
    ]

	make_auswertung(test_data)

if __name__ == "__main__":

    monitor_system_test()
