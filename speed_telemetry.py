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


            time.sleep(0.015)  # Capture at 66Hz

    except KeyboardInterrupt:
        asm.close()
        print("\nCapture stopped.")


if __name__ == "__main__":
    speed_telemetry()