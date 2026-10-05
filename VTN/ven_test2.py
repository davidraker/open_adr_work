import asyncio
from datetime import timedelta
from openleadr import OpenADRClient, enable_default_logging

enable_default_logging()

client = OpenADRClient(
    ven_name="ven123",
    vtn_url='http://127.0.0.1:8080/OpenADR2/Simple/2.0b'
)

# --- callbacks used when VTN requests data ---
async def size_cb(*_): return 10500
async def device_type_cb(*_): return 1                  # 0=cooling only, 1=heat pump
async def unloading_type_cb(*_): return 0               # 0=continuous, 1=discrete
async def bench_cool_cb(*_): return 7200
async def bench_heat_cb(*_): return 6800
async def vendor_cb(*_): return "Acme HVAC"
async def rev_cb(*_): return "R3"
async def model_cb(*_): return "HP-48K-2S"

async def inst_power_cb(*_): return 4300
async def op_state_cb(*_): return 1                     # per your Table 7 mapping
async def override_state_cb(*_): return 0

resource_id = "hvac-001"

# ---------- Table 5: x-AHRI_STATIC ----------
client.add_report(size_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Size",
                  report_type="reading", reading_type="Direct Read", measurement="x_ahri_Rated_Load")

client.add_report(device_type_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Device_Type",
                  report_type="reading", reading_type="Direct Read", measurement="x-ahri_Type")

client.add_report(unloading_type_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Unloading_Type",
                  report_type="reading", reading_type="Direct Read", measurement="x-ahri_UnloadingType")

client.add_report(bench_cool_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Benchmark_Power_Cooling",
                  report_type="reading", reading_type="Direct Read", measurement="W")

client.add_report(bench_heat_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Benchmark_Power_Heating",
                  report_type="reading", reading_type="Direct Read", measurement="W")

client.add_report(vendor_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Vendor_Name",
                  report_type="reading", reading_type="Direct Read", measurement='Name of manufacturer')

client.add_report(rev_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Device_Revision",
                  report_type="reading", reading_type="Direct Read", measurement="Revision number")

client.add_report(model_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATIC", report_name="x-AHRI-STATIC", r_id="Model_Number",
                  report_type="reading", reading_type="Direct Read", measurement='Model number of HVAC system (ASCII)')

# ---------- Table 6: x-AHRI_STATUS (1 minute) ----------
one_min = timedelta(minutes=1)

client.add_report(inst_power_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATUS", report_name="TELEMETRY_STATUS", r_id="Inst_Power",
                  report_type="reading", reading_type="Direct Read", measurement="W",
                  sampling_rate=one_min)

client.add_report(op_state_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATUS", report_name="TELEMETRY_STATUS", r_id="Operational_State",
                  report_type="reading", reading_type="Direct Read", measurement="Integer",
                  sampling_rate=one_min)

client.add_report(override_state_cb, resource_id=resource_id,
                  report_specifier_id="x-AHRI_STATUS", report_name="TELEMETRY_STATUS", r_id="Override_State",
                  report_type="reading", reading_type="Direct Read", measurement="Discrete",
                  sampling_rate=one_min)

asyncio.get_event_loop().run_until_complete(client.run())