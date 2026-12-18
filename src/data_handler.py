import csv
import os
from src.utils import read_csv, write_csv
class DataHandler:
    def __init__(self):
        pass

    def simulate_portfolio_growth(self, initial_investment, years_to_retirement, annual_contribution):
        # Simulate portfolio growth using Monte Carlo simulation
        # Placeholder for actual implementation
        portfolio_values = [initial_investment + annual_contribution] * (years_to_retirement + 1)
        return portfolio_values

    def load_data(self, input_path):
        return read_csv(input_path)

    def save_data(self, output_path, data):
        write_csv(output_path, data)
