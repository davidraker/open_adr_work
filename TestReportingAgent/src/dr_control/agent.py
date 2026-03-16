import logging
import sys

from volttron.platform.vip.agent import Agent, Core, RPC
from volttron.platform.agent.utils import setup_logging, vip_main

setup_logging()
_log = logging.getLogger(__name__)
__version__ = 0.1


class DRControlAgent(Agent):
    def __init__(self, config_path=None, *args, **kwargs):
        self.config_path = config_path
        super(DRControlAgent, self).__init__(*args, **kwargs)
        _log.debug('##### AGENT INIT COMPLETE ######')

    @Core.receiver('onstart')
    def on_start(self, _):
        report_specifier_id, r_id = self.vip.rpc.call('openadr.ven', 'add_report_capability', 'flexibility_report',
                                                      resource_id='MyResource', report_duration=5,
                                                      report_name='x-FORECAST_AVAILABILITY',
                                                      report_type='deltaUsage', reading_type='x-notApplicable',
                                                      unit='powerReal (W)', scale='k', sampling_rate='PT1H',
                                                      report_data_source='ven_id_123',
                                                      measurement='FORECAST_Power_60mShoulder').get(timeout=5)

        _log.debug(f'###### ADD REPORT RETURNS: report_specifier_id: {report_specifier_id}, r_id: {r_id}')


    @RPC.export
    def flexibility_report(self, date_from, date_to, sampling_interval):
        _log.debug(f'######### FLEXIBILITY REPORT RECEIVED REQUEST --- '
                   f'date_from: {date_from}, date_to: {date_to}, sampling_interval: {sampling_interval}')
        return [
            ("2024-06-14T01:00:00Z", 0), ("2024-06-14T12:00:00Z", 0), ("2024-06-14T13:00:00Z", 100),
            ("2024-06-14T15:00:00Z", 0), ("2024-06-14T01:00:00Z", 0)
        ]


if __name__ == '__main__':
    sys.exit(vip_main(DRControlAgent))
