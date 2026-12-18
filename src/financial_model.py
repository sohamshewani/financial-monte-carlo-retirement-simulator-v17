import csv
import os
import numpy as np
from src.utils import read_csv, write_csv
from src.data_handler import DataHandler
from src.tax_loss_harvesting_engine import TaxLossHarvestingEngine
from src.reporting_tool import ReportingTool
class FinancialModel:
    def __init__(self, config_path):
        self.config = self.load_config(config_path)
        self.data_handler = DataHandler()
        self.tax_loss_harvesting = TaxLossHarvestingEngine()
        self.reporting_tool = ReportingTool()

    def load_config(self, config_path):
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
        return config

    def simulate(self):
        # Load initial data
        initial_investment = self.config['financial_model']['initial_investment']
        years_to_retirement = self.config['financial_model']['years_to_retirement']
        annual_contribution = self.config['financial_model']['annual_contribution']

        # Simulate portfolio growth
        portfolio_values = self.data_handler.simulate_portfolio_growth(
            initial_investment, years_to_retirement, annual_contribution
        )

        # Apply tax loss harvesting if enabled
        if self.config['tax_loss_harvesting']['enabled']:
            portfolio_values = self.tax_loss_harvesting.apply(portfolio_values)

        # Generate reports
        self.reporting_tool.generate(portfolio_values)

    def load_data(self, input_path):
        return self.data_handler.load_data(input_path)

    def save_data(self, output_path, data):
        self.data_handler.save_data(output_path, data)

    def run(self, input_path, output_path):
        self.load_data(input_path)
        self.simulate()
        self.save_data(output_path, self.reporting_tool.results)
