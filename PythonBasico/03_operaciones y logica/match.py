dia = 6
match dia:
    case 1:
        print("Hoy es lunes")
    case 2: 
        print("Hoy es martes")
    case 3:
        print("Hoy es miércoles")
    case 4:
        print("Hoy es jueves")
    case 5:
        print("Hoy es viernes")
    case 6: 
        print("Hoy es sabado")
    case 7: 
        print("Hoy es domingo")
    case _: 
        print("No coincide con ninguna de las opciones")


perfo = input("¿De cuál perforación te interesa conocer su nivel de dolor?: ").lower()

match perfo: 
    case "lobulo" | "lóbulo":
        print("Nivel de dolor: 2/10 - El menos doloroso, es tejido blando.")
    case "smile": 
        print("Nivel de dolor: 4/10 - Es delgada y superficial, pero incómoda.")
    case "ombligo":
        print("Nivel de dolor: 6/10 - Puede doler más si hay poca piel.")
    case "nostril":
        print("Nivel de dolor: 5/10 - Molesto y hace lagrimear un poco.")
    case "septum":
        print("Nivel de dolor: 4/10 - Si se perfora en el punto correcto duele poco.")
    case "tragus": 
        print("Nivel de dolor: 6/10 - Cartílago grueso, presión intensa.")
    case "helix" | "hélix": 
        print("Nivel de dolor: 6/10 - Cartílago, dolor moderado.")
    case "ceja":
        print("Nivel de dolor: 3/10 - Bastante tolerable.")
    case "lengua": 
        print("Nivel de dolor: 5/10 - Rápido, pero la inflamación molesta después.")
    case "conch":
        print("Nivel de dolor: 7/10 - Cartílago interno grueso.")
    case "daith":
        print("Nivel de dolor: 7/10 - Zona pequeña y cartílago firme.")
    case "rook":
        print("Nivel de dolor: 8/10 - Uno de los más dolorosos en la oreja.")
    case _: 
        print("Aún no rankeamos esa perfo.")