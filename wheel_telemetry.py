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

                #CAPTURE TYRE CONTACT POINT
                front_left_w_cp         = sm.Physics.tyre_contact_point.front_left
                front_right_w_cp        = sm.Physics.tyre_contact_point.front_right
                rear_left_w_cp          = sm.Physics.tyre_contact_point.rear_left
                rear_right_w_cp         = sm.Physics.tyre_contact_point.rear_right

                #CAPTURE TYRE  CONTACT NORMAL
                front_left_w_cn         = sm.Physics.tyre_contact_normal.front_left
                front_right_w_cn        = sm.Physics.tyre_contact_normal.front_right
                rear_left_w_cn          = sm.Physics.tyre_contact_normal.rear_left
                rear_right_w_cn         = sm.Physics.tyre_contact_normal.rear_right

                #CAPTURE TYRE CONTACT HEADING
                front_left_w_ch         = sm.Physics.tyre_contact_heading.front_left
                ront_right_w_ch         = sm.Physics.tyre_contact_heading.front_right
                rear_left_w_ch          = sm.Physics.tyre_contact_heading.rear_left
                rear_right_w_ch         = sm.Physics.tyre_contact_heading.rear_right

                #CAPTURE SLIT RATION
                front_left_w_sr           = sm.Physics.slip_ratio.front_left
                front_right_w_sr           = sm.Physics.slip_ratio.front_right
                rear_left_w_sr           = sm.Physics.slip_ratio.rear_left
                rear_right_w_sr            = sm.Physics.slip_ratio.rear_right

                #CAPTURE SLIT ANGLE
                front_left_w_sa            = sm.Physics.slip_angle.front_left
                front_right_w_sa         = sm.Physics.slip_angle.front_right
                rear_left_w_sa             = sm.Physics.slip_angle.rear_left
                rear_right_w_sa           = sm.Physics.slip_angle.rear_right

                #CAPTURE TRACTION CONTROL
                traction_control = sm.Physics.tc
                print(rear_right_w_ch)

                # front_left_w
                # front_right_w
                # rear_left_w
                # rear_right_w



                #CAPTURE ROAD TEMP
                road_temparture = sm.Physics.road_temp

            time.sleep(0.015)  # Capture at 66Hz

    except KeyboardInterrupt:
        asm.close()
        print("\nCapture Closed")

if __name__ == "__main__":
    wheel_telemetry()