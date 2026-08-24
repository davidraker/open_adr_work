import os
import asyncio
import logging

from datetime import datetime, timezone, timedelta
from openleadr import OpenADRServer, enable_default_logging
from functools import partial

from openleadr.service import service, handler, VTNService
from openleadr.service.report_service import ReportService
from openleadr import enums, objects, utils

enable_default_logging()
logger = logging.getLogger('openleadr')

PORT = os.getenv("VTN_PORT", 8080)
HOST = os.getenv("VTN_HOST", "0.0.0.0")


@handler('oadrRegisterReport')
async def register_ahri_report(self, payload):
    """
    Handle the VENs reporting capabilities.
    """
    logger.info('RECEIVED REPORT REGISTRATION REQUEST.')
    report_requests = []

    if payload.get('reports') is None:
        logger.info('NO REPORTS FOUND IN REQUEST.')
        # If the client does not send any reports, reply with an empty oadrRegisteredReport message.
        return 'oadrRegisteredReport', {'report_requests': []}

    for report in payload['reports']:
        logger.info(f'GOT REPORT REG FROM VEN_ID: {payload["ven_id"]}')
        if payload['ven_id'] not in self.registered_reports:
            logger.info('IT IS A NEW VEN_ID.')
            self.registered_reports[payload['ven_id']] = []

        report_copy = report.copy()
        logger.info(f'REPORT NAME STARTS AS: {report_copy["report_name"]}')
        report_copy['report_name'] = report_copy['report_name'][9:]
        logger.info(f'REPORT NAME AFTER TRIM: {report_copy["report_name"]}')
        self.registered_reports[payload['ven_id']].append(report_copy)

        if report['report_name'] in ['x-METADATA_x-AHRI_STATUS', 'x-METADATA_x-AHRI_STATIC']:
            results = await utils.await_if_required(self.on_register_report(report))
        else:
            logger.warning("Reports other than x-AHRI_STATUS and x-AHRI_STATIC are not yet supported. "
                           f"Skipping report with name {report['report_name']}.")
            report_requests.append(None)
            continue

        # Perform some rudimentary checks on the returned type
        if results is not None:
            if not isinstance(results, list):
                logger.error("Your on_register_report handler must return a list of tuples or None; "
                             f"it returned '{results}' ({results.__class__.__name__}).")
                results = None
            else:
                for i, r in enumerate(results):
                    if r is None:
                        continue
                    if not isinstance(r, tuple):
                        logger.error("Your on_register_report handler must return a list of tuples or None; "
                                     f"The first item from the list was '{r}' ({r.__class__.__name__}).")
                        results[i] = None
        report_requests.append(results)
    utils.validate_report_request_tuples(report_requests, mode='full')

    for i, report_request in enumerate(report_requests):
        if report_request is None or len(report_request) == 0 or all(rrq is None for rrq in report_request):
            continue
        # Check if all sampling rates per report_request are the same
        sampling_interval = min(rrq[2] for rrq in report_request if isinstance(rrq, tuple))
        if not all(rrq is not None and report_request[0][2] == sampling_interval for rrq in report_request):
            logger.error("OpenADR does not support multiple different sampling rates per "
                         "report. OpenLEADR will set all sampling rates to "
                         f"{sampling_interval}")

    # Form the report request
    oadr_report_requests = []
    for i, report_request in enumerate(report_requests):
        if report_request is None or len(report_request) == 0 or all(rrq is None for rrq in report_request):
            continue

        orig_report = payload['reports'][i]
        report_specifier_id = orig_report['report_specifier_id']
        report_request_id = utils.generate_id()
        specifier_payloads = []
        for rrq in report_request:
            if len(rrq) == 3:
                r_id, callback, sampling_interval = rrq
                report_interval = sampling_interval
            elif len(rrq) == 4:
                r_id, callback, sampling_interval, report_interval = rrq

            report_description = utils.find_by(orig_report['report_descriptions'], 'r_id', r_id)
            reading_type = report_description['reading_type']
            specifier_payloads.append(objects.SpecifierPayload(r_id=r_id,
                                                               reading_type=reading_type))
            # Append the callback to our list of known callbacks
            self.report_callbacks[(report_request_id, r_id)] = callback

        # Add the ReportSpecifier to the ReportRequest
        report_specifier = objects.ReportSpecifier(report_specifier_id=report_specifier_id,
                                                   granularity=sampling_interval,
                                                   report_back_duration=report_interval,
                                                   specifier_payloads=specifier_payloads)

        # Add the ReportRequest to our outgoing message
        oadr_report_requests.append(objects.ReportRequest(report_request_id=report_request_id,
                                                          report_specifier=report_specifier))

    # Put the report requests back together
    response_type = 'oadrRegisteredReport'
    response_payload = {'report_requests': oadr_report_requests}

    # Store the requested reports
    self.requested_reports[payload['ven_id']] = oadr_report_requests
    return response_type, response_payload


    async def on_register_reports(self, payload):
        print('IN ON REGISTER REPORTS')
        print(f"payload: {payload}")
        results = [self.on_register_report(ven_id=payload['ven_id'],
                                           resource_id=rd.get('report_data_source', {}).get('resource_id'),
                                           measurement=rd['measurement']['description'],
                                           unit=rd['measurement']['unit'],
                                           scale=rd['measurement']['scale'],
                                           min_sampling_interval=rd['sampling_rate']['min_period'],
                                           max_sampling_interval=rd['sampling_rate']['max_period'])
                   for rd in report['report_descriptions']]
        results = await utils.gather_if_required(results)
        print(f"results: {results}")
        "should return either:"
        " None "
        " or (callback, sampling_interval)"
        " or (callback, sampling_interval, reporting_interval)."

async def on_create_party_registration(registration_info):
    """
    Inspect the registration info and return a ven_id and registration_id.

    Utility Setup informs the VTN of information about the VEN. The equipment shall respond with
     the following values indicated:
        1. VEN ID, only if this is a re-registration request
        2. profile = 2.0b
        3. transport = HTTP
        4. XML signature use = N
        5. VENName = ASCII string (optional)
        6. pull mode = Y
    The VTN’s response to a successful registration contains:
        1. registration ID (for reregistration or cancellation)
        2. VEN ID
        3. VTN ID
        4. profiles (and associated transports)
        5. polling interval
        6. service or extension data
    """
    print(f"PARTY REGISTRTION")
    if registration_info['ven_name'] == 'ven123':
        ven_id = 'ven_id_123'
        registration_id = 'reg_id_123'
        return ven_id, registration_id
    else:
        return False


async def on_register_report(report):
    """
    Inspect a report offering from the VEN and return a callback and sampling interval for receiving the reports.
    """
    print(f"\nREPORT REGISTRTION: {report}\n")
    requests = []
    callback = report_callback
    # callback = partial(on_update_report,
    #                    ven_id=ven_id,
    #                    resource_id=resource_id,
    #                    measurement=measurement)
    for description in report['report_descriptions']:
        sampling_interval = description.get('sampling_rate', {}).get('min_period')
        # TODO: an optional fourth parameter is the reporting interval (for sets of multiple samples).
        requests.append((description['r_id'], callback, sampling_interval))
    return requests


# RECEIVED_REPORT = {
#     'duration': datetime.timedelta(seconds=3600),
#     'report_descriptions': [
#         {
#             'r_id': '06099956-c10e-428d-9dc5-32e1bfb25768',
#             'report_data_source': {'resource_id': 'Device001'},
#             'report_type': 'reading',
#             'reading_type': 'Direct Read',
#             'sampling_rate': {'min_period': datetime.timedelta(seconds=300), 'max_period': datetime.timedelta(seconds=300),
#                        'on_change': False},
#      'measurement': {'name': 'customUnit', 'description': 'power', 'unit': 'None', 'scale': 'none'}}],
#                    'report_request_id': 0, 'report_specifier_id': 'Device001-x-AHRI_STATUS',
#                    'report_name': 'x-METADATA_x-AHRI_STATUS',
#                    'created_date_time': datetime.datetime(2026, 7, 15, 15, 18, 29, 833424,
#                                                           tzinfo=datetime.timezone.utc)}

async def report_callback(payload):
    # TODO: Create XML Schemata for x-AHRI_STATUS and x-AHRI_STATIC reports.
    # TODO: Validate XML Schema for this report.
    print(f"\nRECEIVED REPORT CALLBACK: { payload}\n")


# async def on_update_report(data, ven_id, resource_id, measurement):
#     """
#     Callback that receives report data from the VEN and handles it.
#     """
#     for time, value in data:
#         print(
#             f"Ven {ven_id} reported {measurement} = {value} at time {time} for resource {resource_id}"
#         )
#

async def event_response_callback(ven_id, event_id, opt_type):
    """
    Callback that receives the response from a VEN to an Event.
    """
    print(f"VEN {ven_id} responded to Event {event_id} with: {opt_type}")


def ven_lookup(ven_id):
    return {
        'ven_id': 'ven_id_123',
        'ven_name': 'ven123',
    }


# MonkeyPatch OpenLEADR classes:
#ReportService.register_report = register_ahri_report
setattr(enums.REPORT_NAME, 'x-AHRI_STATUS', 'x-AHRI_STATUS')
setattr(enums.REPORT_NAME, 'x-METADATA_x-AHRI_STATUS', 'x-METADATA_x-AHRI_STATUS')
setattr(enums.REPORT_NAME, 'x-AHRI_STATIC', 'x-AHRI_STATIC')
setattr(enums.REPORT_NAME, 'x-METADATA_x-AHRI_STATIC', 'x-METADATA_x-AHRI_STATIC')

# Create the server object
vtn_id = 'myvtn'
server = OpenADRServer(vtn_id=vtn_id, http_host=HOST, http_port=PORT)
# server.services['report_service'] = ReportService(vtn_id)
# server.services['poll_service'].report_service = server.services['report_service']


# Add the handler for client (VEN) registrations
server.add_handler('on_create_party_registration',
                   on_create_party_registration)

# Add the handler for report registrations from the VEN
server.add_handler('on_register_report', on_register_report)

# # Add a prepared event for a VEN that will be picked up when it polls for new messages.
# server.add_event(ven_id='ven_id_123',
#                  signal_name='simple',
#                  signal_type='level',
#                  intervals=[{
#                      'dtstart':
#                      datetime.now(timezone.utc) + timedelta(minutes=5),
#                      'duration':
#                      timedelta(minutes=60),
#                      'signal_payload':
#                      100.0
#                  }],
#                  callback=event_response_callback)

# Run the server on the asyncio event loop
loop = asyncio.get_event_loop()
loop.create_task(server.run())
loop.run_forever()

# foo = {
#         'duration': datetime.timedelta(seconds=3600),
#         'report_descriptions': [
#             {
#                 'r_id': 'a797a0e1-0aa1-42d1-8b44-d46cc6a1c8f0',
#                 'report_data_source': {'resource_id': 'Device001'},
#                 'report_type': 'reading',
#                 'reading_type': 'Direct Read',
#                 'sampling_rate': {'min_period': datetime.timedelta(seconds=300),
#                                   'max_period': datetime.timedelta(seconds=300),
#                                   'on_change': False},
#                 'measurement': {
#                     'name': 'customUnit',
#                     'description': 'power',
#                     'unit': 'None',
#                     'scale': 'none'}
#             }
#         ],
#        'report_request_id': 0,
#        'report_specifier_id': 'x-AHRI_STATUS',
#        'report_name': 'METADATA_TELEMETRY_USAGE',
#        'created_date_time': datetime.datetime(2026, 7, 14, 21, 26, 8, 188433, tzinfo=datetime.timezone.utc)
# }
#
# REPORT_REGISTRTION = {
#     'duration': datetime.timedelta(seconds=3600),
#     'report_descriptions': [
#         {
#             'r_id': '2663701b-6309-4a35-b390-96726e240539',
#             'report_data_source': {'resource_id': 'Device001'},
#             'report_type': 'reading',
#             'reading_type': 'Direct Read',
#             'sampling_rate': {'min_period': datetime.timedelta(seconds=300), 'max_period': datetime.timedelta(seconds=300), 'on_change': False},
#             'measurement': {
#                 'name': 'customUnit',
#                 'description': 'power',
#                 'unit': 'None',
#                 'scale': 'none'
#             }
#         }
#     ],
#     'report_request_id': 0,
#     'report_specifier_id': 'Device001-x-AHRI_STATUS',
#     'report_name': 'x-METADATA_x-AHRI_STATUS',
#     'created_date_time': datetime.datetime(2026, 7, 15, 18, 31, 49, 583006, tzinfo=datetime.timezone.utc)
# }
