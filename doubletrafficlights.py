import time 
import multiprocessing 

global_turn = True 
# Truth for North South 
# # False for West East 
def flip_global_turn(): 
    global global_turn 
    global_turn = not global_turn 
    
def set_global_turn_not_me(boolean, who="someone"): 
    global global_turn 
    global_turn = not boolean 
    print(who, " changed global turn", boolean, not boolean) 
    
def is_my_turn_yet(my_turn, for_how_many_seconds): 
    count = 0 
    while(True): 
        if(my_turn == global_turn): 
            return 
        else: time.sleep(1) 
        count+= 1 
        if(count >= for_how_many_seconds): 
            return
        
def traffic_lights(lights_name = "", turn=True): 
    global global_turn 
    if(lights_name): lights_name = "at " + lights_name 
    if(not turn == global_turn): 
        print("Red Lights", lights_name) 
        is_my_turn_yet(turn, 15)
    if(not global_turn == turn): 
        flip_global_turn() 
    while(True): 
        print("Green Lights", lights_name) 
        is_my_turn_yet(not turn, 10) # Make sure your turn does not end while green 
        print("Yellow Lights", lights_name) 
        is_my_turn_yet(not turn, 5) # Make sure your turn does not end while yellow 
        set_global_turn_not_me(turn) 
        print("Red Lights", lights_name) 
        is_my_turn_yet(turn, 15)# If it does not become my turn within 15 secound, I make it my turn set_global_turn_not_me(not turn)# Double nots, sets it to my turn 
    
def turn_printer(): 
    global global_turn 
    while(True): 
        print(global_turn) 
        time.sleep(1) 
        
if(__name__ == "__main__"): 
    traffic_lights_multi_thread = multiprocessing.Event() 
    try: 
        Turn_monitor = multiprocessing.Process(target = turn_printer, args=({}))# No args here 
        North_traffic = multiprocessing.Process(target = traffic_lights, args=({"North Station"})) 
        South_traffic = multiprocessing.Process(target = traffic_lights, args=({"South Station"}))# Use the {} or else it will think the string needs to broken into char 
        West_traffic = multiprocessing.Process(target = traffic_lights, args=("West Station", False)) 
        East_traffic = multiprocessing.Process(target = traffic_lights, args=("East Station", False)) 
            
        Turn_monitor.start() 
        North_traffic.start() 
        South_traffic.start() 
        West_traffic.start() 
        East_traffic.start() 
        
    except KeyboardInterrupt: 
        print("User ended traffic lights task") 
        traffic_lights_multi_thread.set() 
    
    except ValueError as e: 
        print("Failure")
        print(e)