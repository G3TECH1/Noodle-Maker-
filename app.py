"""
This is an Automatic Instant Noodle
Maker Machine, Like avending machine that 
makes hot noodles

"""

# The Machine Component
# Water Tank(Valve) o/c
# Water Flow 100ml/sec
# Bucket (Collects water) limit 500ml

# Heat System
# Temprature Range 0 to 100ºc
# Heater control (can inrease +5ºc per second, or decrease -5ºc per seconds
#Target Temprature(Must maintain between 75ºc to 80ºc)

#Noodle Despenser
#Noodle Portion: Each trigger drop 1 portion of dry noodle
#Cooking Time: Noodle needs to cook for exactly 120 seconds(2 mins)

#Seasoning Dispensers:
#Each dispenser releases ingredents when triggered:
# Ketchup Valve: Release 1ml per trigger
# Sausage Valve: Release 1ml per trigger
# Powder Valve: Releases 1ml per trigger
# 
# ------ Recipe for 1 Bowl of Noodle -------
# 
# 300ml water(boiled)
# 1 portion noodle (cooked for 120 sec) 
# 3ml ketchup
# 2ml sausage
# 3ml powder






def is_temp_ok(current_temp):
    if current_temp >= 75 and current_temp <= 80:
        return "Temprature ok"
    elif current_temp < 75:
        return "Temprature is too low"
    else:
        return "Temperature is too high"

def add_seasoning(ketchup_ml, sausage_ml, powder_ml):
    if ketchup_ml == 3 and sausage_ml == 2 and powder_ml == 3:
        return "Recipe ok"
    else:
        return "Recipe not ok, ketchup = 3g, sausage = 2g, powder = 3g"


# Machine control

def fill_bucket(target_amount):
        seconds = target_amount / 100
        return f"Needs {seconds}sec to fill the {target_amount}ml"
    

def heat_water(current_temp, target_temp):
    # Increase temp by 5°c 
    diff_in_sec = target_temp - current_temp
    sec = diff_in_sec / 5

    return f"Needs {sec}sec to reach {target_temp}°c"

def maintain_temp(current_temp, target_temp):
    # Range is 75 -80°c
     
    if current_temp < target_temp:
        return "Increase"
    elif current_temp > target_temp:
        return "Decrease"
    else:
        return "Maintain"
    

def cook_noodle(sec):
    if sec >= 120 :
        return "Ready"
    else:
        return "Cooking"


def dispense_all_seasoning():
    ketchup = 1 * 3
    sausage = 1 * 2
    powder = 1 * 3
    return {"Ketchup":ketchup, "Sausage":sausage, "Powder":powder}




""" ------- Starting of the Noodle maker -----"""

class Water_System():
    tank_captcity = int(5000)
    current_water_in_tank = int(5000)
    bucket_capcity = int(500)
    current_water_in_bucket = int()
    current_temperature = int(25)
    is_valve_open = bool(False)

    def open_water_valve(self,seconds):
        default_ml = 100
        self.current_water_in_bucket = seconds * default_ml
        self.current_water_in_tank = 5000 - self.current_water_in_bucket

    def close_valve(self):
        self.is_valve_open = False
    
    def heat_up(self, sec):
        self.current_temperature = (sec * 5) + self.current_temperature

    def cool_down(self, sec):
        self.current_temperature = (sec * 5) - self.current_temperature
    
    def empty_bucket(self):
        self.current_water_in_bucket = 0


# water_system = Water_System()
# water_system.open_water_valve(3)

# print(water_system.current_water_in_tank)
# print(water_system.current_water_in_bucket)

# water_system.cool_down(12)
# print(water_system.current_temperature)

class Dispenser:
    # name = str()
    # capacity = int()
    # current_amount = int(capacity)
    # ml_per_trigger = int()

    def __init__(self, name, capacity, ml_per_trigger=1):
        self.name = name
        self.capacity = capacity
        self.current_amount = capacity
        self.ml_per_trigger = ml_per_trigger

    def trigger(self ,times):
        total_ml = min(self.current_amount, self.ml_per_trigger * times)
        self.current_amount -= total_ml
        return total_ml
    
    def refill(self):
        self.current_amount = self.capacity
    
    def get_status(self):
        return f"""
        {self.name} - 
        Capacity: {self.capacity}ml, 
        Current Amount: {self.current_amount}ml, 
        ML per Trigger: {self.ml_per_trigger}ml
        """

# ketchup = Dispenser("Ketchup", capacity=1000, ml_per_trigger=1)
# dispensed = ketchup.trigger(3)
# print(dispensed)
# print(ketchup.current_amount)
# print(ketchup.get_status())


import time
class NoodleMachine():
    def __init__(self):
        self.water_system = Water_System()
        self.noodle_dispenser = Dispenser("Noodles", 50)
        self.ketchup_dispenser = Dispenser("Ketchup", capacity=1000)
        self.sausage_dispenser = Dispenser("sausage", capacity=1000)
        self.powder_dispener = Dispenser("powder", capacity=1000)
        self.noodle_made = 0

    def make_noodle(self):
        print("Filling water 💧......")
        self.water_system.open_water_valve(3)

        print("🔥 Heating up water")
        seconds_to_heat = (77 - self.water_system.current_temperature)/5
        self.water_system.heat_up(seconds_to_heat)

        print("🍝 Droping one portion of Noodle into the bucket")
        self.noodle_dispenser.trigger(1)

        print("Cooking Noodles might take up to 2mins 🕔")
        time.sleep(120)

        print("Adding seasoning")
        self.ketchup_dispenser.trigger(3)
        self.powder_dispener.trigger(3)
        self.sausage_dispenser.trigger(2)

        print("Noodle is ready, Bon Apetite 👍🏿")
        self.noodle_made +=1

        self.water_system.empty_bucket()

    
    def get_machine_status(self, initial=False):
        status = f"\n{'=' * 50}\n {'INITIAL' if initial else 'FINAL'} STATUS:\n{'-' * 50}\n"

        status += f"Water Tank: {self.water_system.current_water_in_tank}ml / 5000ml\n"
        status += f"Bucket: {self.water_system.current_water_in_bucket}ml/500ml\n"
        status += f"Temperature; {self.water_system.current_temperature}°C\n"
        status += self.ketchup_dispenser.get_status()+ "\n"
        status += self.sausage_dispenser.get_status() + "\n"
        status += self.powder_dispener.get_status() + "\n"
        status += f"{self.noodle_dispenser.get_status()}\n"
        status += f"✅ Noodles Made: {self.noodle_made}\n"
        status += f"{'-' * 50}\n"

        return status



noodleMachine = NoodleMachine()
print(noodleMachine.get_machine_status(initial=True))
noodleMachine.make_noodle()
noodleMachine.make_noodle()
print(noodleMachine.get_machine_status())