from databricks.sdk import WorkspaceClient
from databricks.sdk.service.catalog import MonitorTimeSeries, MonitorSnapshot

class LakehouseMonitoringClient:
    def __init__(self, workspace_client:WorkspaceClient=None):
        self.workspace_client = workspace_client

    def create_monitor(self, ):
        pass