import asyncio
import logging

from datetime import datetime, timedelta
import openleadr
from openleadr import enums
from openleadr.objects import Measurement

openleadr.enable_default_logging()
logger = logging.getLogger('openadr')

setattr(openleadr.enums.REPORT_NAME, 'x-AHRI_STATUS', 'x-AHRI_STATUS')
setattr(openleadr.enums.REPORT_NAME, 'x-METADATA_x-AHRI_STATUS', 'x-METADATA_x-AHRI_STATUS')
setattr(openleadr.enums.REPORT_NAME, 'x-AHRI_STATIC', 'x-AHRI_STATIC')
setattr(openleadr.enums.REPORT_NAME, 'x-METADATA_x-AHRI_STATIC', 'x-METADATA_x-AHRI_STATIC')
openleadr.enums._MEASUREMENT_DESCRIPTIONS['override_state'] = 'OverrideState'
enums._ACCEPTABLE_UNITS['override_state'] = ('discrete',)
enums._MEASUREMENT_NAMESPACES['override_state'] = 'ahri1380'
setattr(enums.MEASUREMENTS, 'OVERRIDE_STATE', Measurement(name='override_state',
                                                          description=enums._MEASUREMENT_DESCRIPTIONS['override_state'],
                                                          unit=enums._ACCEPTABLE_UNITS['override_state'][0],
                                                          scale='none'))
print(f"@@@@@@@@ MEASUREMENTS: {enums.MEASUREMENTS.members}: {enums.MEASUREMENTS.values}")

ahri_static_report_schema = {
    'report_specifier_id': 'VEN123-AHRI_STATIC',
    'report_name': 'x-AHRI_STATIC',
    'report_descriptions': [
        {
            'r_id': 'size',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'size',
                'item_description': 'Size of the unit',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'device_type',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'device_type',
                'item_description': '0=cooling only, 1=heat pump',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'unloading_type',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'unloading_type',
                'item_description': '0=Continuously variable power, 1=Discretely variable power',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'benchmark_power_cooling',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'benchmark_power_cooling',
                'item_description': 'Benchmark power for HVAC in cooling mode.',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'benchmark_power_heating',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'benchmark_power_heating',
                'item_description': 'Benchmark power for HVAC in heating mode.',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'vendor_name',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'vendor_name',
                'item_description': 'Name of the manufacturer.',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'device_revision',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'device_revision',
                'item_description': 'Revision Number.',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'model_number',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=10),
                'max_period': timedelta(minutes=15),
                'on_change': False
            },
            'measurement': {
                'item_name': 'model_number',
                'item_description': 'Model number of HVAC system (ASCII)',
                'item_units': 'custom_unit',
                'si_scale_code': None
            }
        }
    ]
}

ahri_status_report_schema = {
    'report_specifier_id': 'VEN123-AHRI_STATUS',
    'report_name': 'x-AHRI_STATUS',
    'report_descriptions': [
        {
            'r_id': 'inst_power',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=60),
                'max_period': timedelta(minutes=60),
                'on_change': False
            },
            'measurement': {
                'item_name': 'inst_power',
                'item_description': 'Size of the unit',
                'item_units': 'W',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'operational_state',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=60),
                'max_period': timedelta(minutes=60),
                'on_change': False
            },
            'measurement': {
                'item_name': 'operational_state',
                'item_description': 'Operational state of the unit',
                'item_units': 'integer',
                'si_scale_code': None
            }
        },
        {
            'r_id': 'override_state',
            'report_type': 'reading',
            'reading_type': 'direct_read',
            'report_subject': {
                'resource_ids': ['Device001']
            },
            'report_data_source': {
                'resource_ids': ['Device001']
            },
            'sampling_rate': {
                'min_period': timedelta(seconds=60),
                'max_period': timedelta(minutes=60),
                'on_change': False
            },
            'measurement': {
                'item_name': 'override_state',
                'item_description': 'Override state of the unit',
                'item_units': 'discrete',
                'si_scale_code': None
            }
        }
    ]
}


# Callback that generates your report data
async def ahri_static_signal(date_from, date_to, sampling_interval):
    # Retrieve and format custom data from your backend
    return [
        (datetime.now() - timedelta(5), 42),
        (datetime.now(), 23)
]

client = openleadr.OpenADRClient(ven_name='ven123', vtn_url='http://127.0.0.1:8080/OpenADR2/Simple/2.0b')
# Register the custom report with the VTN
client.add_report(
    callback=ahri_static_signal,
    data_collection_mode='full',
    report_specifier_id='Device001-x-AHRI_STATUS',
    report_name='TELEMETRY_STATUS',
    resource_id='Device001',
    sampling_rate=timedelta(minutes=1),
    r_id='Inst Power',
    report_type='reading',
    reading_type='Direct Read',
    # unit='W'
)

client.add_report( # TODO: Is it possible to register the entire report? OpenLEADR seems to want to parse one measurement at at time.
    callback=ahri_static_signal,
    data_collection_mode='full',
    report_specifier_id='Device001-x-AHRI_STATUS',
    report_name='TELEMETRY_STATUS',
    resource_id='Device001',
    r_id='Operational State',
    report_type='reading',
    reading_type='Direct Read',
    # unit='Integer',
    sampling_rate=timedelta(minutes=1),
)

client.add_report(
    callback=ahri_static_signal,
    data_collection_mode='full',
    report_specifier_id='Device001-x-AHRI_STATUS',
    report_name='TELEMETRY_STATUS',
    resource_id='Device001',
    sampling_rate=timedelta(minutes=1),
    r_id='Override State',
    report_type='reading',
    reading_type='Direct Read',
    #unit='Discrete',
)
# Run the server on the asyncio event loop
loop = asyncio.get_event_loop()
loop.create_task(client.run())
loop.run_forever()