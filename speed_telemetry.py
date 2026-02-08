from pyaccsharedmemory import accSharedMemory
import time

# Initialize the shared memory reader
asm = accSharedMemory()


def speed_telemetry():
    print("--- Listener Started. Waiting for Assetto Corsa... ---")

    try:
        while True:
            # Read the current snapshot
            sm = asm.read_shared_memory()

            if sm is not None:
                # 1. Capture Driver Inputs (Physics)
                speed       = sm.Physics.speed_kmh
                rpm         = sm.Physics.rpm
                gas         = sm.Physics.gas * 100
                turbo       = sm.Physics.turbo_boost * 100
                gear        = sm.Physics.gear
                breake      = sm.Physics.brake * 100

                #Will acccess the wheel_slip class and its attributes
                wheel_slip         = sm.Physics.wheel_slip
                front_left_w_slip  = wheel_slip.front_left
                front_right_w_slip = wheel_slip.rear_right
                rear_left_w_slip   = wheel_slip.front_left
                rear_right_w_slip  = wheel_slip.rear_right

            time.sleep(0.015)  # Capture at 66Hz

    except KeyboardInterrupt:
        asm.close()
        print("\nCapture stopped.")


if __name__ == "__main__":
    speed_telemetry()