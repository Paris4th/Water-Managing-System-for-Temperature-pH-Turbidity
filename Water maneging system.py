def temperature_inverter():
    t_min = float(input("Enter the acceptable minimum Temperature of the water in Fahrnheit:   "))
    t_max = float(input("Enter the acceptable maximum Temperature of the water in Fahrnheit:   "))
    temp_C1 = ( t_min - 18 ) / 32
    temp_C2 = ( t_max - 18 ) / 32
    t_range = ( temp_C1 , temp_C2 )
    t_raw =float(input("Enter the acceptable measured Temperature of the water in Fahrnheit:   "))
    temp_CR = ( t_raw - 18 ) / 32
    Temperature = temp_CR
    if Temperature < 0 or Temperature > 100 :
            print(f"Temperture must be between 0{chr(176)}C and 100{chr(176)}C")
    else:
        print('')
    print (f"Temperature : {Temperature}{chr(176)}")

def pH_level_Sensor():
    old_pH_max = int (input("Enter the old maximum value of the pH:   "))
    old_pH_min = int (input("Enter the old minimum value of the pH:   "))
    pH_raw = float (input("Enter the measured pH level:   "))

    new_pH_range = new_pH_min + new_pH_max
    new_pH_max = float (input("Enter the new maximum value of the pH:  ")) 
    new_pH_min = float (input("Enter the new minimum value of the pH:  "))

    pH_scaled = ((pH_raw - old_pH_min)/( old_pH_max - old_pH_min)) * (new_pH_max - new_pH_min) + new_pH_min
    print (f"The pH is : {pH_scaled}") 

def Tbt():
    import math

    tbt_max = int (input("Enter th maximum value of the turbidity(NTU):   "))
    tbt_min = int (input("Enter th minimum value of the turbidity(NTU):   "))
    tbt_raw = int (input("Enter th measured value of the turbidity(NTU):   "))
    
    tbt_range = tbt_min , tbt_max

    tbt_scaled = math.pow(math.e, tbt_raw)
    print (f"Turbidity (scaled): {Tbt}")






def Water_Monitoring_System():
        print ("""Water Quality Monitouring system""")
        while True :
            options =input("""
                            What will we be doing today??
                        1) Temperature measure
                        2) pH level measurer
                        3) Turbidity measurer
                        4) Exit the system
                """)     
            if options == "1":
                temperature_inverter()
                
            elif options == "2":
                pH_level_Sensor()

            elif options == "3":
                Tbt()
            else:
                print ("Good bye")
        print("""Scaled Readings""")
        print (f"Turbidity (scaled): {Tbt}")
        print (f"The pH is : {pH_scaled}")
        print (f"Temperature : {Temperature}{chr(176)}")

if __name__ == "__main__":
     Water_Monitoring_System()

  

    