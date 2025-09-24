import time

def traffic_lights(lights_name = ""):
    if(lights_name):
        lights_name = "at " + lights_name
    while(True):
        print("Green Lights", lights_name)
        time.sleep(10)
        print("Yellow Lights", lights_name)
        time.sleep(10)
        print("Red Lights", lights_name)
        time.sleep(10)


if(__name__ == "__main__"):
    traffic_lights("North Station")
    traffic_lights("South Station")

    traffic_lights("West Station")
    traffic_lights("East Station")