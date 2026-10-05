import datetime

request = {
    'oadrPayload': {
        '@xmlns:xsi': 'http://www.w3.org/2001/XMLSchema-instance',
        '@xmlns:xsd': 'http://www.w3.org/2001/XMLSchema',
        '@xmlns': 'http://openadr.org/oadr-2.0b/2012/07',
        'oadrSignedObject': {
            'oadrRegisterReport': {
                '@xmlns:d3p1': 'http://docs.oasis-open.org/ns/energyinterop/201110',
                '@d3p1:schemaVersion': '2.0b',
                'requestID': {
                    '@xmlns': 'http://docs.oasis-open.org/ns/energyinterop/201110/payloads',
                    '#text': '9d7a462e5b'
                },
                'oadrReport': [
                    {
                        'duration': {'@xmlns': 'urn:ietf:params:xml:ns:icalendar-2.0', 'duration': 'PT2H'},
                        'oadrReportDescription': {
                            'd3p1:rID': 'resource1_status',
                            'd3p1:reportDataSource': {'d3p1:resourceID': 'resource1'},
                            'd3p1:reportType': 'x-resourceStatus',
                            'd3p1:readingType': 'x-notApplicable',
                            'marketContext': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06',
                                              '#text': 'http://MarketContext1'},
                            'oadrSamplingRate': {'oadrMinPeriod': 'PT1M', 'oadrMaxPeriod': 'PT1M',
                                                 'oadrOnChange': 'false'}
                        },
                        'd3p1:reportRequestID': '0',
                        'd3p1:reportSpecifierID': '789ed6cd4e_telemetry_status',
                        'd3p1:reportName': 'METADATA_TELEMETRY_STATUS',
                        'd3p1:createdDateTime': '2022-03-23T17:15:38.641062Z'
                    },
                    {
                        'duration': {'@xmlns': 'urn:ietf:params:xml:ns:icalendar-2.0', 'duration': 'PT2H'},
                        'oadrReportDescription': [
                            {
                                'd3p1:rID': 'resource1_energy',
                                'd3p1:reportDataSource': {'d3p1:resourceID': 'resource1'},
                                'd3p1:reportType': 'usage',
                                'energyReal': {
                                    '@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/power',
                                    'itemDescription': 'RealEnergy',
                                    'itemUnits': 'Wh',
                                    'siScaleCode': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/siscale',
                                                    '#text': 'n'}
                                },
                                'd3p1:readingType': 'Direct Read',
                                'marketContext': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06',
                                                  '#text': 'http://MarketContext1'},
                                'oadrSamplingRate': {'oadrMinPeriod': 'PT1M', 'oadrMaxPeriod': 'PT1M',
                                                     'oadrOnChange': 'false'}
                            },
                            {
                                'd3p1:rID': 'resource1_power',
                                'd3p1:reportDataSource': {'d3p1:resourceID': 'resource1'},
                                'd3p1:reportType': 'usage',
                                'powerReal': {
                                    '@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/power',
                                    'itemDescription': 'RealPower',
                                    'itemUnits': 'W',
                                    'siScaleCode': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/siscale',
                                                    '#text': 'n'},
                                    'powerAttributes': {'hertz': '60', 'voltage': '110', 'ac': 'false'}
                                },
                                'd3p1:readingType': 'Direct Read',
                                'marketContext': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06',
                                                  '#text': 'http://MarketContext1'},
                                'oadrSamplingRate': {'oadrMinPeriod': 'PT1M', 'oadrMaxPeriod': 'PT1M',
                                                     'oadrOnChange': 'false'}
                            }
                        ],
                        'd3p1:reportRequestID': '0',
                        'd3p1:reportSpecifierID': '789ed6cd4e_telemetry_usage',
                        'd3p1:reportName': 'METADATA_TELEMETRY_USAGE',
                        'd3p1:createdDateTime': '2022-03-23T17:15:38.641062Z'
                    },
                    {
                        'duration': {'@xmlns': 'urn:ietf:params:xml:ns:icalendar-2.0', 'duration': 'PT2H'},
                        'oadrReportDescription': [
                            {
                                'd3p1:rID': 'resource1_energy',
                                'd3p1:reportDataSource': {'d3p1:resourceID': 'resource1'},
                                'd3p1:reportType': 'usage',
                                'energyReal': {
                                    '@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/power',
                                    'itemDescription': 'RealEnergy',
                                    'itemUnits': 'Wh',
                                    'siScaleCode': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/siscale',
                                                    '#text': 'n'}
                                },
                                'd3p1:readingType': 'Direct Read',
                                'marketContext': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06',
                                                  '#text': 'http://MarketContext1'},
                                'oadrSamplingRate': {'oadrMinPeriod': 'PT1M', 'oadrMaxPeriod': 'PT1M',
                                                     'oadrOnChange': 'false'}
                            },
                            {
                                'd3p1:rID': 'resource1_power',
                                'd3p1:reportDataSource': {'d3p1:resourceID': 'resource1'},
                                'd3p1:reportType': 'usage',
                                'powerReal': {
                                    '@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/power',
                                    'itemDescription': 'RealPower', 'itemUnits': 'W',
                                    'siScaleCode': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06/siscale',
                                                    '#text': 'n'},
                                    'powerAttributes': {'hertz': '60', 'voltage': '110', 'ac': 'false'}
                                },
                                'd3p1:readingType': 'Direct Read',
                                'marketContext': {'@xmlns': 'http://docs.oasis-open.org/ns/emix/2011/06',
                                                  '#text': 'http://MarketContext1'},
                                'oadrSamplingRate': {'oadrMinPeriod': 'PT1M', 'oadrMaxPeriod': 'PT1M',
                                                     'oadrOnChange': 'false'}
                            }
                        ],
                        'd3p1:reportRequestID': '0',
                        'd3p1:reportSpecifierID': '789ed6cd4e_history_usage',
                        'd3p1:reportName': 'METADATA_HISTORY_USAGE',
                        'd3p1:createdDateTime': '2022-03-23T17:15:38.641062Z'}
                ],
                'd3p1:venID': 'trane'
            }
        }
    }
}

parsed = (
    'oadrRegisterReport',
    {
        'request_id': '9d7a462e5b',
        'reports': [
            {
                'duration': datetime.timedelta(seconds=7200),
                'report_descriptions': [
                    {
                        'r_id': 'resource1_status',
                        'report_data_source': {'resource_id': 'resource1'},
                        'report_type': 'x-resourceStatus',
                        'reading_type': 'x-notApplicable',
                        'market_context': 'http://MarketContext1',
                        'sampling_rate': {
                            'min_period': datetime.timedelta(seconds=60),
                            'max_period': datetime.timedelta(seconds=60),
                            'on_change': False
                        }
                    }
                ],
                'report_request_id': 0,
                'report_specifier_id': '789ed6cd4e_telemetry_status',
                'report_name': 'METADATA_TELEMETRY_STATUS',
                'created_date_time': datetime.datetime(2022, 3, 23, 17, 15, 38, 641062, tzinfo=datetime.timezone.utc)
            },
            {
                'duration': datetime.timedelta(seconds=7200),
                'report_descriptions': [
                    {
                        'r_id': 'resource1_energy',
                        'report_data_source': {'resource_id': 'resource1'},
                        'report_type': 'usage',
                        'reading_type': 'Direct Read',
                        'market_context': 'http://MarketContext1',
                        'sampling_rate': {'min_period': datetime.timedelta(seconds=60),
                                          'max_period': datetime.timedelta(seconds=60),
                                          'on_change': False},
                        'measurement': {'name': 'energyReal',
                                        'description': 'RealEnergy',
                                        'unit': 'Wh',
                                        'scale': 'n'}},
                    {
                        'r_id': 'resource1_power',
                        'report_data_source': {'resource_id': 'resource1'},
                        'report_type': 'usage',
                        'reading_type': 'Direct Read',
                        'market_context': 'http://MarketContext1',
                        'sampling_rate': {'min_period': datetime.timedelta(seconds=60),
                                          'max_period': datetime.timedelta(seconds=60),
                                          'on_change': False},
                        'measurement': {'name': 'powerReal',
                                        'power_attributes': {'hertz': 60, 'voltage': 110, 'ac': False},
                                        'description': 'RealPower',
                                        'unit': 'W',
                                        'scale': 'n'}
                    }
                ],
                'report_request_id': 0,
                'report_specifier_id': '789ed6cd4e_telemetry_usage',
                'report_name': 'METADATA_TELEMETRY_USAGE',
                'created_date_time': datetime.datetime(2022, 3, 23, 17, 15, 38, 641062, tzinfo=datetime.timezone.utc)
            },
            {
                'duration': datetime.timedelta(seconds=7200),
                'report_descriptions': [
                    {
                        'r_id': 'resource1_energy',
                        'report_data_source': {'resource_id': 'resource1'},
                        'report_type': 'usage',
                        'reading_type': 'Direct Read',
                        'market_context': 'http://MarketContext1',
                        'sampling_rate': {'min_period': datetime.timedelta(seconds=60),
                                          'max_period': datetime.timedelta(seconds=60),
                                          'on_change': False},
                        'measurement': {'name': 'energyReal',
                                        'description': 'RealEnergy',
                                        'unit': 'Wh',
                                        'scale': 'n'}},
                    {
                        'r_id': 'resource1_power',
                        'report_data_source': {'resource_id': 'resource1'},
                        'report_type': 'usage',
                        'reading_type': 'Direct Read',
                        'market_context': 'http://MarketContext1',
                        'sampling_rate': {'min_period': datetime.timedelta(seconds=60),
                                          'max_period': datetime.timedelta(seconds=60),
                                          'on_change': False},
                        'measurement': {'name': 'powerReal',
                                        'power_attributes': {'hertz': 60, 'voltage': 110, 'ac': False},
                                        'description': 'RealPower',
                                        'unit': 'W',
                                        'scale': 'n'}
                    }
                ],
                'report_request_id': 0,
                'report_specifier_id': '789ed6cd4e_history_usage',
                'report_name': 'METADATA_HISTORY_USAGE',
                'created_date_time': datetime.datetime(2022, 3, 23, 17, 15, 38, 641062, tzinfo=datetime.timezone.utc)
            }
        ],
        'ven_id': 'trane'
    }
)


sent_registration = {
    'duration': datetime.timedelta(seconds=3600),
    'report_descriptions': [
        {
            'r_id': 'e0f0e7c4-408a-47a2-81e4-4e87dc8d316e',
            'report_data_source': {'resource_id': 'Device001'},
            'report_type': 'reading',
            'reading_type': 'Direct Read',
            'sampling_rate': {'min_period': datetime.timedelta(seconds=30), 'max_period': datetime.timedelta(seconds=30), 'on_change': False}
        }
    ],
    'report_request_id': 0,
    'report_specifier_id': 'Device001-x-AHRI_STATUS',
    'report_name': 'METADATA_TELEMETRY_STATUS',
    'created_date_time': datetime.datetime(2026, 9, 1, 14, 14, 43, 941229, tzinfo=datetime.timezone.utc)}

sent_registration_new = {
    'duration': datetime.timedelta(seconds=3600),
    'report_descriptions': [
        {
            'r_id': 'Inst Power',
            'report_data_source': {'resource_id': 'Device001'},
            'report_type': 'reading',
            'reading_type': 'Direct Read',
            'sampling_rate': {'min_period': datetime.timedelta(seconds=60), 'max_period': datetime.timedelta(seconds=60), 'on_change': False}
        },
        {
            'r_id': 'Operational State',
            'report_data_source': {'resource_id': 'Device001'},
            'report_type': 'reading',
            'reading_type': 'Direct Read',
            'sampling_rate': {'min_period': datetime.timedelta(seconds=60), 'max_period': datetime.timedelta(seconds=60), 'on_change': False}
        },
        {
            'r_id': 'Override State',
            'report_data_source': {'resource_id': 'Device001'},
            'report_type': 'reading',
            'reading_type': 'Direct Read',
            'sampling_rate': {'min_period': datetime.timedelta(seconds=60), 'max_period': datetime.timedelta(seconds=60), 'on_change': False}
        }
    ],
    'report_request_id': 0,
    'report_specifier_id': 'Device001-x-AHRI_STATUS',
    'report_name': 'METADATA_TELEMETRY_STATUS',
    'created_date_time': datetime.datetime(2026, 9, 1, 15, 7, 22, 786018, tzinfo=datetime.timezone.utc)
}