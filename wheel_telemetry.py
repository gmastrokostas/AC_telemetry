from pyaccsharedmemory import accSharedMemory
import time


# Initialize the shared memory reader
asm = accSharedMemory()

def wheel_telemetry():
    print("--- Listener Started. Waiting for Assetto Corsa... ---")
    try:
        while True:
            sm = asm.read_shared_memory()

            if sm is not None:
                #CAPTURE WHEEL SLIP TELEMETRY
                # Will acccess the wheel_slip class and its attributes
                wheel_slip = sm.Physics.wheel_slip
                #
                front_left_w_slip = wheel_slip.front_left
                front_right_w_slip = wheel_slip.rear_right
                rear_left_w_slip = wheel_slip.front_left
                rear_right_w_slip = wheel_slip.rear_right
                print(front_left_w_slip, front_right_w_slip)

                #CAPTURE WHEEL ANGULAR SPEED.
                wheel_angular_speed   = sm.Physics.wheel_angular_s
                #
                front_left_w_speed    = sm.Physics.wheel_angular_s.front_left
                front_right_w_speed   = sm.Physics.wheel_angular_s.front_right
                rear_left_w_speed     = sm.Physics.wheel_angular_s.rear_left
                rear_right_w_speed    = sm.Physics.wheel_angular_s.rear_right

                # CAPTURE WHEEL PRESSURE
                wheel_pressure        = sm.Physics.wheel_pressure
                #
                front_left_w_pressure  = sm.Physics.wheel_pressure.front_left
                front_right_w_pressure = sm.Physics.wheel_pressure.front_right
                rear_left_w_pressure   = sm.Physics.wheel_pressure.rear_left
                rear_right_w_pressure  = sm.Physics.wheel_pressure.rear_right

                #CAPTURE TIRE TEMP
                tyre_temp              = sm.Physics.tyre_core_temp
                front_left_w_tmp       = sm.Physics.tyre_core_temp.front_left
                front_right_w_tmp      = sm.Physics.tyre_core_temp.front_right
                rear_left_w_tmp        = sm.Physics.tyre_core_temp.rear_left
                rear_right_w_tmp       = sm.Physics.tyre_core_temp.rear_right

            time.sleep(0.015)  # Capture at 66Hz

    except KeyboardInterrupt:
        asm.close()
        print("\nCapture Closed")

if __name__ == "__main__":
    wheel_telemetry()