def serverueberwachung():
    print("=== Server-/Router-Überwachung ===")

    
    cpu = float(input("CPU-Auslastung in %: "))
    ping = float(input("Ping-Antwortzeit in ms: "))
    traffic = float(input("Netzwerk-Traffic in Mbit/s: "))

    print()

    # Szenario 1 – Alarm (einseitige Verzweigung)
    if cpu > 80:
        print("WARNUNG: Hohe CPU-Auslastung!")

    # Szenario 2 – Erreichbarkeit (zweiseitige Verzweigung)
    if ping <= 50:
        print("Verbindung ist stabil.")
    else:
        print("Verbindung ist langsam / Timeout!")

    # Szenario 3 – Traffic (mehrseitige Verzweigung)
    if traffic < 100:
        print("Traffic-Status: Gering (Grüne Phase)")
    elif traffic <= 500:
        print("Traffic-Status: Normal (Gelbe Phase)")
    else:
        print("Traffic-Status: Kritisch/Überlastung (Rote Phase)")



serverueberwachung()